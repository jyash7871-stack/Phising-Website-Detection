# 🛡️ Phishing Website Detection System

A Machine Learning-based web application that identifies potentially phishing URLs using URL feature extraction and a trained Random Forest Classifier.

The application allows users to enter a website URL and receive a prediction indicating whether the URL appears legitimate or potentially malicious, along with phishing and legitimate probability scores.

## 📌 Project Overview

Phishing attacks use deceptive websites and URLs to trick users into revealing sensitive information such as passwords, banking credentials and personal data.

This project aims to identify potentially malicious URLs by analysing their characteristics and applying a machine learning classification model.

The system extracts 18 URL-based features and passes them to a trained Random Forest model to classify the submitted URL.

The application is developed using Streamlit, providing a simple and interactive interface for real-time URL analysis.

## ✨ Key Features

- **URL Analysis:** Accepts website URLs for phishing detection.
- **Feature Extraction:** Extracts 18 URL-based features using a custom feature extraction module.
- **Machine Learning Classification:** Uses a trained Random Forest Classifier to predict URL legitimacy.
- **Probability Scores:** Displays phishing and legitimate probability percentages.
- **Interactive Interface:** Built with Streamlit for easy interaction.
- **Feature Inspection:** Allows users to view the extracted features used during prediction.
- **Input Validation:** Handles empty inputs and prediction errors.

## 🧠 How It Works

The application follows a machine learning-based detection pipeline:

1. **User Input:** The user enters a website URL.
2. **Feature Extraction:** The URL is processed by the custom feature extraction module.
3. **Feature Processing:** The extracted 18 features are converted into a Pandas DataFrame and arranged according to the model's expected feature order.
4. **Model Prediction:** The trained Random Forest Classifier analyses the extracted features.
5. **Probability Calculation:** The model generates phishing and legitimate probability scores.
6. **Result Display:** Streamlit displays the prediction and corresponding probability percentages.

### System Workflow

```text
        User Enters URL
               |
               ▼
       URL Feature Extraction
               |
               ▼
       Extract 18 Features
               |
               ▼
       Feature Preprocessing
               |
               ▼
      Random Forest Classifier
               |
               ▼
       Prediction & Probabilities
               |
               ▼
        Streamlit Interface
               |
          ┌────┴────┐
          ▼         ▼
       Phishing  Legitimate
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Feature data processing |
| Scikit-learn | Machine learning classification |
| Random Forest | URL classification model |
| Joblib | Loading the trained ML model |

## 📂 Project Structure

```text
Phising-Website-Detection/
│
├── app.py
│
├── src/
│   └── feature_extraction_v2.py
│
├── models/
│   └── random_forest_model_v2.pkl
│
├── requirements.txt
│
├── .gitignore
│
└── README.md
```

### Important Files

- `app.py` – Main Streamlit application responsible for user interaction, model loading and prediction.
- `src/feature_extraction_v2.py` – Extracts 18 features from the submitted URL.
- `models/random_forest_model_v2.pkl` – Trained Random Forest classification model.
- `requirements.txt` – Project dependency list.

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/jyash7871-stack/Phising-Website-Detection.git
```

### 2. Navigate to the Project Directory

```bash
cd Phising-Website-Detection
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install streamlit pandas scikit-learn joblib
```

### 5. Run the Application

```bash
streamlit run app.py
```

### 6. Open the Application

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open it in your browser to access the Phishing Website Detection application.

## 🖥️ Application Usage

1. Launch the Streamlit application.
2. Enter a website URL in the input field.
3. Click the **Check URL** button.
4. Wait for the feature extraction and classification process.
5. View the prediction and phishing/legitimate probability scores.
6. Expand the feature inspection section to view the extracted URL characteristics.

## 📊 Model Output

The application provides:

- **Phishing Probability:** Estimated probability that the submitted URL belongs to the phishing class.
- **Legitimate Probability:** Estimated probability that the submitted URL belongs to the legitimate class.
- **Classification Result:** Displays whether the URL is potentially phishing or appears legitimate.
- **Extracted Features:** Displays the 18 features used by the machine learning model.

## 🚀 Future Improvements

- Improve detection performance using additional machine learning algorithms.
- Introduce explainable AI to identify the features influencing individual predictions.
- Add batch URL analysis through CSV uploads.
- Develop a browser extension for direct URL checking.
- Integrate external threat intelligence sources.
- Improve the interface with additional visualisations and security insights.

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes.

Machine learning predictions are not a guarantee of website safety. A website classified as legitimate may still be malicious, and a phishing probability score should not be treated as a definitive security verdict.

Always exercise caution when visiting unfamiliar websites or sharing sensitive information.

## 👨‍💻 Author

**Yash Jaiswal**

GitHub: https://github.com/jyash7871-stack

**Manyata Deshpande**
GitHub : https://github.com/manyatadeshpande14-arch


Project Repository: https://github.com/jyash7871-stack/Phising-Website-Detection

---

⭐ If you find this project interesting, consider giving the repository a star!