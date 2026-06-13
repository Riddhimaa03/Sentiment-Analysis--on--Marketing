import streamlit as st
import joblib
import pandas as pd

# Load model and vectorizer
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Page config
st.set_page_config(page_title="Sentiment Analyzer", page_icon="🧠", layout="centered")

# -------------------- SIDEBAR --------------------
with st.sidebar:
    st.header("🧰 App Settings")

    # 🎨 Theme Toggle (Dummy Example)
    theme = st.radio("Select Theme", ["Light", "Dark"], index=0)
    st.markdown("---")

    # 📁 Upload CSV File
    st.subheader("📤 Upload CSV for Batch Testing")
    uploaded_file = st.file_uploader("Upload a CSV file with a 'Text' column")

    if uploaded_file is not None:
        try:
            batch_df = pd.read_csv(uploaded_file)

            if "Text" in batch_df.columns:
                batch_clean = batch_df["Text"].astype(str).apply(lambda x: x.strip())
                batch_vec = vectorizer.transform(batch_clean)
                batch_pred = model.predict(batch_vec)
                batch_df["Predicted Sentiment"] = ["Positive" if p == 1 else "Negative" for p in batch_pred]

                st.success("✅ Predictions done! Scroll down to see results.")
                st.dataframe(batch_df[["Text", "Predicted Sentiment"]])

                # Optional: Download
                st.download_button("📥 Download Results as CSV", data=batch_df.to_csv(index=False),
                                   file_name="sentiment_results.csv", mime="text/csv")

            else:
                st.error("❌ CSV must contain a 'Text' column.")

        except Exception as e:
            st.error(f"⚠️ Error reading CSV: {e}")

    st.markdown("---")

    # ℹ️ About/Contact Section
    st.subheader("📞 About This App")
    st.info("""
    This is a mini Amazon review sentiment classifier built using:
    - Streamlit
    - Scikit-learn
    - TF-IDF NLP

    📧 Contact: jhalakgupta2003@gmail.com 
    💻 GitHub: https://github.com/jhalakgupta04
    """)

# -------------------- MAIN AREA --------------------

# App Title
st.title("🧠 Amazon Review Sentiment Analyzer")
st.markdown("Enter a review below and find out if it's **Positive** or **Negative**!")

# Review Input
review = st.text_area("📝 Enter your product review here:")

# Predict Button
if st.button("🔍 Predict Sentiment"):
    if review.strip() == "":
        st.warning("⚠️ Please enter some text to analyze.")
    else:
        vector = vectorizer.transform([review])
        prediction = model.predict(vector)[0]

        if prediction == 1:
            st.success("🟢 Positive Review 😊")
        else:
            st.error("🔴 Negative Review 😠")

# Divider
st.markdown("---")

# Feedback Box
st.subheader("💬 Share Your Feedback")
feedback = st.text_input("Your Feedback")

if st.button("📩 Submit Feedback"):
    if feedback.strip() != "":
        st.success("✅ Thanks for your feedback!")
        with open("user_feedback.txt", "a", encoding="utf-8") as f:
            f.write(feedback + "\n")
    else:
        st.warning("⚠️ Feedback box is empty!")

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit | by **Jhalak**")
