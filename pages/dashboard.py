import streamlit as st
import pandas as pd
import altair as alt
from config import ESTIMATES
from ui import hero, kpi, PALETTE

hero(
    "Turn waste into value ♻️",
    "AI jo recyclable kachre ko pehchanta hai, uska weight aur scrap value nikalta hai, "
    "aur batata hai kahan kitna kachra jama hai.",
)

# Sample counts (baad mein real data se replace karenge)
counts = {"Can": 120, "HDPE": 45, "PET_Bottle": 310, "Plastic_wrapper": 540, "Tetrapak": 85}
rows = []
for cls, n in counts.items():
    grams, rate = ESTIMATES[cls]
    kg = n * grams / 1000
    rows.append({"Class": cls, "Items": n, "Kg": round(kg, 2), "Value": round(kg * rate, 2)})
df = pd.DataFrame(rows)

c1, c2, c3, c4 = st.columns(4)
c1.markdown(kpi("Items Detected", f"{df['Items'].sum():,}", "▲ 8% vs last week"), unsafe_allow_html=True)
c2.markdown(kpi("Estimated Weight", f"{df['Kg'].sum():.1f} kg", "across 5 classes"), unsafe_allow_html=True)
c3.markdown(kpi("Scrap Value", f"₹ {df['Value'].sum():,.0f}", "recoverable value"), unsafe_allow_html=True)
c4.markdown(kpi("Hotspots", "12", "4 high fill zones"), unsafe_allow_html=True)

st.markdown('<div class="section-title">Waste insights</div>', unsafe_allow_html=True)
left, right = st.columns([3, 2])

with left:
    st.caption("Items detected by class")
    bars = (
        alt.Chart(df)
        .mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8, color="#43A047")
        .encode(
            x=alt.X("Class:N", sort="-y", title=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("Items:Q", title=None),
            tooltip=["Class", "Items", "Kg", "Value"],
        )
        .properties(height=320)
    )
    st.altair_chart(bars, use_container_width=True)

with right:
    st.caption("Share of scrap value (₹)")
    donut = (
        alt.Chart(df)
        .mark_arc(innerRadius=70)
        .encode(
            theta="Value:Q",
            color=alt.Color("Class:N", scale=alt.Scale(range=PALETTE), legend=alt.Legend(orient="bottom")),
            tooltip=["Class", "Value"],
        )
        .properties(height=320)
    )
    st.altair_chart(donut, use_container_width=True)

st.info("💡 Sabse zyada count PET/wrapper ka hai, lekin sabse zyada value **Can** deta hai (₹80/kg).")

st.markdown('<div class="section-title">How it works</div>', unsafe_allow_html=True)
s1, s2, s3, s4 = st.columns(4)
steps = [
    ("📷", "Detect", "YOLO image mein recyclable items dhundta hai."),
    ("🧠", "Classify", "Can, HDPE, PET, wrapper, Tetrapak alag karta hai."),
    ("💰", "Estimate", "Weight aur scrap rate se ₹ value nikalta hai."),
    ("🗺️", "Map", "Kahan kitna kachra hai, high/medium/low dikhata hai."),
]
for col, (icon, title, text) in zip((s1, s2, s3, s4), steps):
    col.markdown(
        f'<div class="step"><div class="num">{icon}</div><b>{title}</b><p>{text}</p></div>',
        unsafe_allow_html=True,
    )

with st.expander("Detailed breakdown"):
    st.dataframe(
        df, use_container_width=True, hide_index=True,
        column_config={"Kg": "Weight (kg)", "Value": st.column_config.NumberColumn("Value (₹)", format="₹ %.0f")},
    )