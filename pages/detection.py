import streamlit as st
import pandas as pd
from PIL import Image
from ultralytics import YOLO
from config import MODEL_PATH, ESTIMATES, DEFAULT
from auth import require_login
require_login()

st.title("📷 Waste Detection")
st.caption("Upload an image to detect recyclables and estimate scrap value")


@st.cache_resource
def load_model():
    return YOLO(str(MODEL_PATH))


if not MODEL_PATH.exists():
    st.error(f"Model not found: {MODEL_PATH}")
    st.stop()

model = load_model()

conf = st.slider("Confidence threshold", 0.05, 0.95, 0.25, 0.05)
file = st.file_uploader("Upload image", type=["jpg", "jpeg", "png"])

if file:
    img = Image.open(file).convert("RGB")

    with st.spinner("Detecting..."):
        result = model.predict(img, conf=conf, verbose=False)[0]

    annotated = result.plot()[..., ::-1]  # BGR -> RGB

    left, right = st.columns(2)
    left.image(img, caption="Original", use_container_width=True)
    right.image(annotated, caption="Detected", use_container_width=True)

    names = [model.names[int(c)] for c in result.boxes.cls]

    if not names:
        st.warning("Kuch detect nahi hua. Confidence kam karke try kar.")
    else:
        rows = []
        for cls in sorted(set(names)):
            n = names.count(cls)
            grams, rate = ESTIMATES.get(cls, DEFAULT)
            kg = n * grams / 1000
            rows.append({"Class": cls, "Count": n, "Weight (kg)": round(kg, 3), "Value (₹)": round(kg * rate, 2)})
        df = pd.DataFrame(rows)

        st.divider()
        c1, c2, c3 = st.columns(3)
        c1.metric("Items", len(names))
        c2.metric("Est. Weight", f"{df['Weight (kg)'].sum():.3f} kg")
        c3.metric("Scrap Value", f"₹ {df['Value (₹)'].sum():.2f}")

        st.dataframe(df, use_container_width=True, hide_index=True)
else:
    st.info("Ek image upload kar.")