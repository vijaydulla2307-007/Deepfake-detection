
import streamlit as st
import numpy as np
import tensorflow as tf
from PIL import Image

st.set_page_config(
    page_title="Deepfake Detection Tool",
    page_icon="🔍",
    layout="centered"
)

@st.cache_resource
def load_model():
    return tf.keras.models.load_model(
        "models/deepfake_cnn_model.keras"
    )

model = load_model()

st.title("Deepfake Detection Tool")
st.write("Upload an image to see the CNN model's prediction.")

st.warning(
    "Experimental demo: this model was trained on a small dataset "
    "with unverified labels. Its predictions are not reliable proof "
    "that an image is real or manipulated."
)

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded image", use_container_width=True)

    if st.button("Analyze Image"):
        resized_image = image.resize((128, 128))
        image_array = np.array(resized_image, dtype=np.float32) / 255.0
        image_array = np.expand_dims(image_array, axis=0)

        score = float(model.predict(image_array, verbose=0)[0][0])

        if score >= 0.5:
            prediction = "FAKE"
        else:
            prediction = "REAL"

        st.subheader(f"Model prediction: {prediction}")
        st.write(f"Model score: {score:.4f}")

        st.caption(
            "This is an experimental model score, not a verified "
            "probability that the image is fake."
        )
