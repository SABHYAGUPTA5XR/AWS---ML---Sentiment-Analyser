import streamlit as st
from textblob import TextBlob

# Set page configuration
st.set_page_config(page_title="AI Sentiment Analyzer", page_icon="🧠")

st.title("🧠 Cloud AI Sentiment Analyzer")
st.write("Enter some text below, and the AI will determine if the sentiment is Positive, Negative, or Neutral.")

# User input
user_input = st.text_area("Enter your text here:", "I am having a fantastic day learning cloud computing!")

if st.button("Analyze Sentiment"):
    if user_input:
        # Perform AI Sentiment Analysis
        blob = TextBlob(user_input)
        polarity = blob.sentiment.polarity
        
        # Determine result
        if polarity > 0.1:
            st.success(f"Positive Sentiment! (Score: {polarity:.2f})")
        elif polarity < -0.1:
            st.error(f"Negative Sentiment! (Score: {polarity:.2f})")
        else:
            st.warning(f"Neutral Sentiment. (Score: {polarity:.2f})")
    else:
        st.warning("Please enter some text to analyze.")