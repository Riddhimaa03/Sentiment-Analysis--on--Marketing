
# 🧠 Amazon Review Sentiment Analyzer

A simple yet powerful Streamlit web app that predicts sentiment (Positive or Negative) from Amazon product reviews using a trained Machine Learning model (Random Forest + TF-IDF).

![App Screenshot](https://via.placeholder.com/800x400.png?text=App+Screenshot)

---

## 🚀 Features

- 🔍 Predict sentiment of single product review
- 📁 Batch sentiment testing with CSV file upload
- 🌗 Light/Dark theme toggle
- 💬 Collects user feedback
- 📱 Mobile responsive layout

---

## 🧰 Tech Stack

- Python 3.10+
- Scikit-learn
- Pandas, NumPy
- Streamlit
- Joblib

---

## 📦 Installation

```bash
git clone https://github.com/your-username/sentiment-analyzer.git
cd sentiment-analyzer
pip install -r requirements.txt
```

---

## 🔧 How to Run

```bash
streamlit run app.py
```

Ensure these files are present in the project folder:
- `app.py`
- `model.pkl`
- `vectorizer.pkl`
- `user_feedback.txt` (auto-created after feedback)

---

## 📊 Model Details

- **Vectorizer:** TF-IDF
- **Model:** Random Forest Classifier
- **Input:** Cleaned review text
- **Output:** Binary classification (0 = Negative, 1 = Positive)

---

## 📁 Project Structure

```
sentiment-analyzer/
├── app.py
├── model.pkl
├── vectorizer.pkl
├── user_feedback.txt
├── Reviews.csv
└── .streamlit/
    └── config.toml
```

---

## 📝 Feedback

Your feedback helps improve this app. Use the built-in text box to submit your thoughts!

---

## 🙋‍♀️ Author

**Jhalak Gupta**  
Made with ❤️ using Python & Streamlit

---

## 🪪 License

This project is licensed under the MIT License.
