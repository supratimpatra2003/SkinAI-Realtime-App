
import streamlit as st
from utils.image_utils import preprocess_image
from utils.hybrid_logic import final_decision
from predict import predict_image
from PIL import Image

st.set_page_config(page_title="SkinAI – Smart Skin Analysis", layout="centered")

st.title("🧴 SkinAI – AI Assisted Skin Analysis")
st.caption("Upload a skin image and answer a few questions for AI-based risk analysis")

uploaded = st.file_uploader("📷 Upload skin image", type=["jpg","png","jpeg"])

itching = st.radio("Do you feel itching?", ["Yes","No"])
pain = st.radio("Do you feel pain?", ["Yes","No"])
duration = st.selectbox("How long is the issue present?", ["< 1 week","1–2 weeks","> 2 weeks"])
spread = st.radio("Is it spreading?", ["Yes","No"])

if uploaded:
    img = Image.open(uploaded)
    st.image(img, caption="Uploaded Image", use_column_width=True)

    if st.button("🔍 Analyze"):
        probs = predict_image(img)
        result = final_decision(probs, itching, pain, duration, spread)

        st.subheader("🧠 AI Result")
        st.success(f"Possible Condition: **{result['condition']}**")
        st.info(f"Confidence: **{result['confidence']}%**")
        st.warning(result['advice'])

st.markdown("---")
st.caption("⚠️ This is an AI-assisted analysis, not a medical diagnosis.")
