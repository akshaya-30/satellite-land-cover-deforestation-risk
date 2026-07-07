import streamlit as st
import tempfile
from PIL import Image

import sys
import os
sys.path.append(os.path.abspath("."))

from src.predict import predict_land_cover
from src.risk_scoring import classify_deforestation_risk

st.set_page_config(
    page_title="Satellite Deforestation Risk Classifier",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Satellite Land Cover & Deforestation Risk Classifier")

st.write(
    "Upload two satellite image patches: one previous image and one current image. "
    "The app predicts land-cover classes and flags possible deforestation risk."
)

col1, col2 = st.columns(2)

with col1:
    previous_file = st.file_uploader("Upload previous satellite image", type=["jpg", "jpeg", "png"], key="previous")

with col2:
    current_file = st.file_uploader("Upload current satellite image", type=["jpg", "jpeg", "png"], key="current")

if previous_file and current_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as prev_tmp:
        prev_tmp.write(previous_file.read())
        previous_path = prev_tmp.name

    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as curr_tmp:
        curr_tmp.write(current_file.read())
        current_path = curr_tmp.name

    previous_class, previous_conf = predict_land_cover(previous_path)
    current_class, current_conf = predict_land_cover(current_path)

    risk = classify_deforestation_risk(previous_class, current_class)

    col1, col2 = st.columns(2)

    with col1:
        st.image(Image.open(previous_path), caption="Previous Image")
        st.write(f"Predicted class: **{previous_class}**")
        st.write(f"Confidence: **{previous_conf:.2f}**")

    with col2:
        st.image(Image.open(current_path), caption="Current Image")
        st.write(f"Predicted class: **{current_class}**")
        st.write(f"Confidence: **{current_conf:.2f}**")

    st.subheader("Risk Assessment")
    st.write(f"**{risk}**")