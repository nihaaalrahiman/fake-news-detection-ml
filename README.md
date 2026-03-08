# 📰 Fake News Detection using Machine Learning

## 📌 Project Overview
This project is a **Machine Learning-based Fake News Detection System** that classifies news articles as **Real** or **Fake**. The system uses Natural Language Processing (NLP) techniques and a Linear Support Vector Machine (LinearSVC) classifier.

The model was trained on a dataset of real and fake news articles and achieved **99.5% accuracy**.

An interactive **Streamlit web application** allows users to input news text and instantly check whether it is likely real or fake.

---

## 🚀 Features
- Detects **Fake vs Real news**
- Uses **Natural Language Processing (NLP)**
- TF-IDF text vectorization
- Machine Learning classification using **LinearSVC**
- Interactive web interface using **Streamlit**
- Fast real-time predictions

---

## 🛠 Technologies Used
- Python
- Scikit-learn
- Pandas
- NumPy
- NLTK
- Streamlit
- Joblib

---

## 📂 Project Structure

---

## ⚙️ How It Works

1. News text is entered by the user.
2. The text is **cleaned and preprocessed**:
   - Lowercasing
   - Removing special characters
   - Removing stopwords
3. Text is converted to numerical features using **TF-IDF Vectorization**.
4. The trained **LinearSVC model** predicts whether the news is **Real or Fake**.

---

## ▶️ How to Run the Project

### 1️⃣ Install dependencies

### 2️⃣ Run the application

### 3️⃣ Open in browser

---

## 📊 Model Performance

Accuracy: **99.52%**

The model was trained using TF-IDF features and evaluated on a test dataset using a train-test split.

---

## 📚 Future Improvements
- Implement **Deep Learning models (BERT, RoBERTa)**
- Add **news URL analysis**
- Integrate **fact-checking APIs**
- Deploy the application online

---

## 👨‍💻 Author
Developed as a **Machine Learning project for academic and portfolio purposes**.
