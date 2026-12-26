
import streamlit as st
from PIL import Image

from utils.prediction import (
    load_model_and_classes,
    predict_disease
)

from utils.recommendations import (
    get_recommendation
)

# Page configuration

st.set_page_config(
    page_title="CropCare AI",
    page_icon="🌱",
    layout="wide"
)

# Custom CSS

st.markdown("""
<style>

.main {
    background-color: #f5fff5;
}

h1 {
    color: #16803c;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #555;
    font-size: 18px;
}

.stButton>button {
    background-color: #16803c;
    color: white;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# Header

# Header

st.title("🌱 AI Crop-Care ")

st.markdown(
    '<p class="subtitle">AI-Based Crop Disease Detection and Treatment Recommendation</p>',
    unsafe_allow_html=True
)

st.divider()

st.subheader("Upload Your Crop Leaf Image")

st.write(
    "Upload a clear photograph of a crop leaf "
    "to check for possible diseases."
)

# Image uploader

uploaded_file = st.file_uploader(
    "Choose a leaf image",
    type=["jpg", "jpeg", "png"]
)

# Load model

@st.cache_resource
def get_model():
    return load_model_and_classes()


if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            image,
            caption="Uploaded Leaf Image",
            use_container_width=True
        )

    with col2:
        st.subheader("Image Details")
        st.write("Image uploaded successfully!")
        st.write("Ready for AI analysis.")

    if st.button("Detect Crop Disease"):

        try:

            with st.spinner("Analyzing the leaf image..."):

                model, class_names = get_model()

                disease, confidence = predict_disease(
                    image,
                    model,
                    class_names
                )

                result = get_recommendation(disease)

            st.divider()

            st.subheader("Detection Results")

            st.success(
                f"Predicted class: {result['status']}"
            )

            st.metric(
                "Model Confidence",
                f"{confidence:.2f}%"
            )

            st.subheader("Disease Information")
            st.write(result["cause"])

            st.subheader("🌿 Recommended Treatment")
            st.success(result["treatment"])

            st.subheader("🛡️ Prevention Tips")
            st.write(result["prevention"])

        except Exception as e:
            st.error(f"Error during disease detection: {e}")

else:

    st.info(
        "Please upload a crop leaf image to begin."
    )

# Footer

st.divider()

st.caption(
    "CropCare AI | AI-Based Agriculture Support System"
)