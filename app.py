import streamlit as st
import joblib
import re
import nltk
from nltk.corpus import stopwords

# Page settings
st.set_page_config(
    page_title="Fake News Detection",
    page_icon="📰",
    layout="centered"
)

# Title
st.title("📰 Fake News Detection System")
st.markdown("### Machine Learning Based News Classifier")
st.write("This application uses TF-IDF vectorization and LinearSVC model to classify news as Real or Fake.")

# Download stopwords
nltk.download('stopwords')
stop_words = set(stopwords.words('english'))

# Load model and vectorizer
model = joblib.load("models/fake_news_model.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")

# Text cleaning function
def clean_text(text):
    text = text.lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'[^a-z\s]', '', text)
    text = ' '.join([word for word in text.split() if word not in stop_words])
    return text

# Input
user_input = st.text_area("Enter News Article Text:", height=200)

if st.button("Analyze"):
    if user_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        cleaned_text = clean_text(user_input)
        vectorized_text = vectorizer.transform([cleaned_text])
        prediction = model.predict(vectorized_text)[0]

        if prediction == 1:
            st.success("✅ This appears to be REAL news.")
        else:
            st.error("❌ This appears to be FAKE news.")

# Footer
st.markdown("---")
st.markdown("Developed using Python, Scikit-learn, and Streamlit.")