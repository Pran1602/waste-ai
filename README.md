# Waste AI

Waste detection and classification app built with YOLOv8 and Streamlit.
It has login, detection, dashboard, analytics, map and admin pages.

## Requirements

- Windows / Linux / Mac
- Python 3.10 or 3.11
- Git

## Setup (on a new laptop)

### 1. Clone the repo

```
git clone https://github.com/Pran1602/waste-ai.git
cd waste-ai
```

### 2. Create a virtual environment and install packages

```
python -m venv env
env\Scripts\activate
pip install -r requirements.txt
```

On Linux / Mac use `source env/bin/activate` instead of `env\Scripts\activate`.

### 3. Add the private files

Some files are **not on GitHub** (too big or secret). Download them from the
shared Drive link:

**Drive link:** `PASTE_YOUR_DRIVE_LINK_HERE`

Extract the zip and copy these into the `waste-ai` folder, in the same place as shown:

| File / Folder | Where to put it |
|---|---|
| `weights/` | `waste-ai/weights/` |
| `models/` | `waste-ai/models/` |
| `yolov8n.pt` | `waste-ai/yolov8n.pt` |
| `yolov8n-cls.pt` | `waste-ai/yolov8n-cls.pt` |
| `users.db` | `waste-ai/users.db` |
| `secrets.toml` | `waste-ai/.streamlit/secrets.toml` |

Final structure should look like this:

```
waste-ai/
├── .streamlit/
│   └── secrets.toml
├── app/
├── models/
├── pages/
├── src/
├── weights/
├── auth.py
├── config.py
├── streamlit_app.py
├── ui.py
├── users.db
├── yolov8n.pt
├── yolov8n-cls.pt
└── requirements.txt
```

### 4. Run the app

```
streamlit run streamlit_app.py
```

The app opens in the browser at `http://localhost:8501`.

## secrets.toml format

If you do not have the file, create `.streamlit/secrets.toml` like this and fill in your own values:

```toml
# example only, put your real values here
KEY_NAME = "your-value-here"
```

Never upload this file to GitHub.

## Common errors

| Error | Fix |
|---|---|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again, or `pip install <module name>` |
| Model / `.pt` file not found | Private files are not copied. Redo step 3 |
| Login page crashes | Check that `users.db` is in the main folder |
| `streamlit` not recognized | Activate the environment first (`env\Scripts\activate`) |
| PowerShell blocks activate | Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` and try again |

## Project structure

- `streamlit_app.py` : main entry point
- `pages/` : login, detection, dashboard, analytics, map, admin, contact
- `src/` : training and evaluation scripts (YOLO, classifier, GAN)
- `auth.py`, `config.py`, `ui.py` : login, settings and shared UI

## Author

Pranav Patil
