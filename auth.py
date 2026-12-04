import hashlib
import hmac
import os
import re
import sqlite3
from contextlib import closing
from pathlib import Path

import streamlit as st
from config import ADMIN_EMAILS

DB_PATH = Path(__file__).parent / "users.db"
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
USER_RE = re.compile(r"^[a-z0-9_]{3,20}$")


def get_db():
    con = sqlite3.connect(DB_PATH)
    con.execute(
        """CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            username TEXT UNIQUE,
            email TEXT UNIQUE NOT NULL,
            pw_hash TEXT,
            salt TEXT,
            provider TEXT NOT NULL DEFAULT 'password',
            created TEXT DEFAULT (datetime('now','localtime')),
            last_login TEXT
        )"""
    )
    # purani users.db ke liye: last_login column jodo
    cols = [r[1] for r in con.execute("PRAGMA table_info(users)")]
    if "last_login" not in cols:
        con.execute("ALTER TABLE users ADD COLUMN last_login TEXT")

    con.execute(
        """CREATE TABLE IF NOT EXISTS login_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            method TEXT,
            ts TEXT DEFAULT (datetime('now','localtime'))
        )"""
    )
    con.commit()
    return con


def _hash(pw: str, salt: bytes) -> str:
    return hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, 200_000).hex()


def _log_login(con, name, email, method):
    con.execute(
        "INSERT INTO login_log (name, email, method) VALUES (?,?,?)",
        (name, email, method),
    )
    con.execute(
        "UPDATE users SET last_login = datetime('now','localtime') WHERE email=?",
        (email,),
    )


def signup(name, username, email, pw, pw2):
    name = name.strip()
    username = username.strip().lower()
    email = email.strip().lower()

    if not (name and username and email and pw):
        return False, "Saari fields bharo."
    if not USER_RE.match(username):
        return False, "Username 3-20 characters ka ho, sirf a-z, 0-9 aur _ allowed."
    if not EMAIL_RE.match(email):
        return False, "Email sahi nahi hai."
    if len(pw) < 6:
        return False, "Password kam se kam 6 characters ka rakho."
    if pw != pw2:
        return False, "Dono passwords match nahi kar rahe."

    salt = os.urandom(16)
    try:
        with closing(get_db()) as con:
            con.execute(
                "INSERT INTO users (name, username, email, pw_hash, salt) VALUES (?,?,?,?,?)",
                (name, username, email, _hash(pw, salt), salt.hex()),
            )
            con.commit()
    except sqlite3.IntegrityError:
        return False, "Ye username ya email pehle se registered hai."
    return True, "ok"


def login(identifier, pw):
    ident = identifier.strip().lower()
    if not ident or not pw:
        return False, "Username/email aur password dono daalo."

    with closing(get_db()) as con:
        row = con.execute(
            "SELECT name, username, email, pw_hash, salt FROM users "
            "WHERE (username=? OR email=?) AND provider='password'",
            (ident, ident),
        ).fetchone()

        if not row:
            return False, "Account nahi mila. Pehle Sign up karo."
        name, username, email, pw_hash, salt = row
        if not hmac.compare_digest(pw_hash, _hash(pw, bytes.fromhex(salt))):
            return False, "Password galat hai."

        _log_login(con, name, email, "password")
        con.commit()

    st.session_state["user"] = {
        "name": name, "username": username, "email": email, "method": "password",
    }
    return True, "ok"


def _register_google(name, email):
    """Google se aaya user DB mein save + login log (har session mein ek baar)."""
    if st.session_state.get("_g_reg") or not email:
        return
    email = email.lower()
    with closing(get_db()) as con:
        con.execute(
            "INSERT OR IGNORE INTO users (name, email, provider) VALUES (?,?, 'google')",
            (name, email),
        )
        _log_login(con, name, email, "google")
        con.commit()
    st.session_state["_g_reg"] = True


def current_user():
    """Logged-in user ka dict, nahi to None."""
    u = st.session_state.get("user")
    if u:
        return u
    try:
        if st.user.is_logged_in:
            name = st.user.get("name") or "User"
            email = st.user.get("email") or ""
            _register_google(name, email)
            return {"name": name, "email": email, "method": "google"}
    except Exception:
        pass
    return None


def is_admin(user):
    if not user:
        return False
    return user.get("email", "").lower() in {e.lower() for e in ADMIN_EMAILS}


def logout():
    u = current_user()
    st.session_state.pop("user", None)
    st.session_state.pop("_g_reg", None)
    if u and u.get("method") == "google":
        st.logout()


def go_auth(mode="Login"):
    """Login page kholo, 'Login' ya 'Sign up' tab ke saath."""
    st.session_state["_auth_pref"] = mode
    st.switch_page("pages/login.py")


def require_login():
    """Protected page ke top pe lagao. Login nahi hai to message dikha ke rok deta hai."""
    user = current_user()
    if user:
        return user
    st.markdown(
        '<div class="hero"><h1>🔐 Login required</h1>'
        "<p>Ye feature use karne ke liye pehle Login ya Sign up karo.</p></div>",
        unsafe_allow_html=True,
    )
    c1, c2, _ = st.columns([1, 1, 4])
    if c1.button("Login", use_container_width=True, key="gate_login"):
        go_auth("Login")
    if c2.button("Sign up", type="primary", use_container_width=True, key="gate_signup"):
        go_auth("Sign up")
    st.stop()