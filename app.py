import streamlit as st
import pandas as pd
import joblib
import sys

# Allow Python to find our V2 feature extractor
sys.path.append("src")

from feature_extraction_v2 import extract_features_v2


# Configure website
st.set_page_config(
    page_title="Phishing Website Detector",
    page_icon="🛡️",
    layout="centered"
)


# Load V2 model
model = joblib.load("models/random_forest_model_v2.pkl")


# Website heading
st.title("🛡️ Phishing Website Detector")

st.write(
    "Enter a URL to check whether it appears "
    "legitimate or potentially phishing."
)

st.warning(
    "This tool provides a machine-learning risk assessment, "
    "not a guarantee that a website is safe."
)


# URL input
url = st.text_input(
    "Enter website URL",
    placeholder="https://example.com"
)


# Check URL button
if st.button("Check URL"):

    if not url.strip():
        st.error("Please enter a URL first.")

    else:
        try:
            # Extract 18 features
            features = extract_features_v2(url.strip())

            # Convert features into DataFrame
            input_data = pd.DataFrame([features])

            # Match training feature order
            input_data = input_data.reindex(
                columns=model.feature_names_in_
            )

            # Predict URL class
            prediction = model.predict(input_data)[0]

            # Get probabilities by class label
            probabilities = model.predict_proba(input_data)[0]

            phishing_probability = probabilities[
                list(model.classes_).index(0)
            ] * 100

            legitimate_probability = probabilities[
                list(model.classes_).index(1)
            ] * 100

            # Display probabilities
            st.subheader("Analysis Results")

            st.write(
                "Phishing probability:",
                round(phishing_probability, 2), "%"
            )

            st.write(
                "Legitimate probability:",
                round(legitimate_probability, 2), "%"
            )

            # Display prediction
            if prediction == 0:
                st.error("⚠️ Potential Phishing URL Detected!")

            else:
                st.success("✅ URL appears legitimate")

            # Display extracted features
            with st.expander("View all 18 extracted features"):
                st.json(features)

        except Exception as e:
            st.error(f"Unable to analyse this URL: {e}")