import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from config import ESTIMATES
from ui import hero, kpi
from auth import require_login
require_login()

hero("Live Waste Map 🗺️", "Pune mein kahan kitna recyclable kachra jama hai: High, Medium ya Low.")

COLORS = {"High": "#E53935", "Medium": "#FB8C00", "Low": "#43A047"}

# Sample data (baad mein real detections se replace karenge)
data = [
    ("Kothrud", 18.5074, 73.8077, 92, 240, "PET_Bottle"),
    ("Baner", 18.5590, 73.7868, 45, 120, "Plastic_wrapper"),
    ("Aundh", 18.5580, 73.8077, 78, 190, "HDPE"),
    ("Hinjewadi", 18.5912, 73.7389, 88, 280, "Can"),
    ("Wakad", 18.5987, 73.7606, 30, 70, "Plastic_wrapper"),
    ("Viman Nagar", 18.5679, 73.9143, 95, 300, "PET_Bottle"),
    ("Hadapsar", 18.5089, 73.9259, 60, 160, "Tetrapak"),
    ("Katraj", 18.4575, 73.8677, 72, 175, "PET_Bottle"),
    ("Shivajinagar", 18.5308, 73.8475, 55, 140, "Can"),
    ("Swargate", 18.5018, 73.8636, 25, 60, "Tetrapak"),
    ("Kharadi", 18.5515, 73.9348, 82, 210, "HDPE"),
    ("Pimpri", 18.6279, 73.7996, 38, 95, "Plastic_wrapper"),
]
df = pd.DataFrame(data, columns=["Location", "Lat", "Lon", "Fill", "Kg", "Top"])
df["Level"] = df["Fill"].apply(lambda x: "High" if x >= 70 else ("Medium" if x >= 40 else "Low"))
df["Value"] = df.apply(lambda r: round(r.Kg * ESTIMATES[r.Top][1], 0), axis=1)

# Summary cards
c1, c2, c3, c4 = st.columns(4)
c1.markdown(kpi("Total Locations", len(df)), unsafe_allow_html=True)
c2.markdown(kpi("🔴 High", (df.Level == "High").sum(), "turant uthana hai"), unsafe_allow_html=True)
c3.markdown(kpi("🟠 Medium", (df.Level == "Medium").sum(), "jaldi bharega"), unsafe_allow_html=True)
c4.markdown(kpi("🟢 Low", (df.Level == "Low").sum(), "theek hai"), unsafe_allow_html=True)

st.write("")
levels = st.multiselect("Filter by fill level", ["High", "Medium", "Low"], default=["High", "Medium", "Low"])
view = df[df.Level.isin(levels)]

st.markdown(
    "".join(f'<span class="chip" style="background:{c}">{l}</span>' for l, c in COLORS.items()),
    unsafe_allow_html=True,
)

m = folium.Map(location=[18.5204, 73.8567], zoom_start=11, tiles="cartodbpositron")
for _, r in view.iterrows():
    color = COLORS[r.Level]
    popup = folium.Popup(
        f"<b>{r.Location}</b><br>Fill: {r.Fill}% ({r.Level})<br>"
        f"Waste: {r.Kg} kg<br>Top item: {r.Top}<br>Est. value: ₹{r.Value:,.0f}",
        max_width=230,
    )
    folium.CircleMarker(
        [r.Lat, r.Lon], radius=8 + r.Kg / 15, color=color, weight=2,
        fill=True, fill_color=color, fill_opacity=0.7,
        popup=popup, tooltip=f"{r.Location} • {r.Level}",
    ).add_to(m)

st_folium(m, height=520, use_container_width=True, returned_objects=[])

st.markdown('<div class="section-title">Location details</div>', unsafe_allow_html=True)
st.dataframe(
    view.sort_values("Fill", ascending=False)[["Location", "Level", "Fill", "Kg", "Top", "Value"]],
    use_container_width=True, hide_index=True,
    column_config={
        "Fill": st.column_config.ProgressColumn("Fill %", min_value=0, max_value=100, format="%d%%"),
        "Kg": "Waste (kg)", "Top": "Top item",
        "Value": st.column_config.NumberColumn("Value (₹)", format="₹ %.0f"),
    },
)