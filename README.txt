
📦 Instructions to Run the Sentiment Analysis Web App (10k Reviews Optimized)

1. 🧠 First, open and run the notebook I gave you: NLP_Amazon_Sentiment_Analysis_Fixed.ipynb
   - This will train a model on 10,000 reviews (fast)
   - It will create model.pkl and vectorizer.pkl in the same folder

2. 📝 Put the generated model.pkl and vectorizer.pkl in the same folder as app.py

3. 🚀 Run the Web App:
   Open terminal in that folder and type:

       streamlit run app.py

4. ✅ The app will open in your browser. Enter any review and see its sentiment.

Note:
- If you haven't installed Streamlit, do:
    pip install streamlit
