import streamlit as st
import pandas as pd
import joblib
import shap
import re
from textblob import TextBlob
import numpy as np

st.set_page_config(page_title="PhishHunter", page_icon="🛡️", layout="wide")

st.markdown("""
<style>
    .main {background-color: #0f172a;}
    h1 {color: #60a5fa; font-size: 2.5rem;}
    .stMetric {background-color: #1e2937; border-radius: 12px; padding: 20px;}
    .highlight {background-color: #1e3a8a; padding: 20px; border-radius: 10px; margin-bottom: 20px;}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ PhishHunter")
st.markdown("**Advanced AI-Powered Phishing Detection System**")

# Hero Section
st.markdown("""
<div class='highlight'>
    <h3>Protect yourself and your organization from sophisticated phishing attacks</h3>
    <p>PhishHunter uses Machine Learning to analyze emails in real-time and provide clear, explainable predictions.</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    st.metric("Emails Analyzed", "82,486")
with col2:
    st.metric("Features Used", "2,500+")

# Load Model and TF-IDF
@st.cache_resource
def load_assets():
    try:
        model = joblib.load('models/phishing_improved.pkl')
        tfidf = joblib.load('models/tfidf_vectorizer.pkl')
        return model, tfidf
    except Exception as e:
        st.error(f"Error loading model: {e}")
        st.info("Please make sure you have trained the model first.")
        return None, None

model, tfidf = load_assets()

if model is None or tfidf is None:
    st.stop()

with st.sidebar:
    st.header("🔍 How It Works")
    st.write("1. Text Analysis")
    st.write("2. URL Scanning")
    st.write("3. Word Pattern Detection")
    st.write("4. SHAP Explainability")

email_text = st.text_area("Paste the full email content here:", height=320, 
                         placeholder="Paste any email (legitimate or suspicious) to analyze...")

if st.button("🔍 Analyze Email", type="primary", use_container_width=True):
    if len(email_text.strip()) < 20:
        st.error("Please enter meaningful email content.")
    else:
        with st.spinner("Analyzing with AI Model..."):
            text_lower = email_text.lower()
            urls = re.findall(r'https?://\S+|www\.\S+', email_text)
            
            handcrafted = {
                'text_length': len(email_text),
                'word_count': len(email_text.split()),
                'urgency_score': sum(1 for w in ['urgent','immediate','verify','password','account','login',
                                                'click here','suspended','alert','compromised','claim'] if w in text_lower),
                'url_count': len(urls),
                'sentiment': TextBlob(email_text).sentiment.polarity,
                'readability_score': 50
            }
            
            tfidf_features = tfidf.transform([email_text]).toarray()
            tfidf_df = pd.DataFrame(tfidf_features, columns=[f'tfidf_{i}' for i in range(tfidf_features.shape[1])])
            
            input_df = pd.concat([pd.DataFrame([handcrafted]), tfidf_df], axis=1)
            input_df.columns = input_df.columns.astype(str)
            
            if hasattr(model, 'feature_names_in_'):
                expected = model.feature_names_in_
                full_df = pd.DataFrame(0, index=[0], columns=expected)
                for col in input_df.columns:
                    if col in full_df.columns:
                        full_df[col] = input_df[col].values
                input_df = full_df
            
            prob = model.predict_proba(input_df)[0][1]
            
            col1, col2 = st.columns([3, 2])
            with col1:
                if prob > 0.50:   
                    st.error(f"🚨 **HIGH RISK — LIKELY PHISHING** ({prob:.1%})")
                    st.markdown("**Recommendation:** Do not click any links. Verify directly on the official website.")
                else:
                    st.success(f"✅ **Likely Legitimate** ({(1 - prob):.1%})")
                    st.markdown("**Recommendation:** Still be cautious with unexpected requests for personal information.")
            with col2:
                st.metric("Phishing Probability", f"{prob:.1%}")
            
            st.write(f"**Detected {len(urls)} URL(s)**")
            if urls:
                st.warning("⚠️ Suspicious URLs detected:")
                for url in urls[:3]:
                    st.code(url)
            
            # SHAP
            st.subheader("📊 Why did the model make this decision?")
            explainer = shap.TreeExplainer(model)
            shap_values = explainer.shap_values(input_df)
            
            if isinstance(shap_values, list):
                shap_values = shap_values[1]
            
            shap_values = np.array(shap_values).flatten()
            feature_names = input_df.columns.tolist()
            
            contributions = []
            tfidf_total = 0.0
            for f, v in zip(feature_names, shap_values):
                if f.startswith('tfidf_'):
                    tfidf_total += v
                else:
                    contributions.append((f, v))
            
            if abs(tfidf_total) > 0.005:
                contributions.append(("TF-IDF Word Patterns", tfidf_total))
            
            contributions.sort(key=lambda x: abs(float(x[1])), reverse=True)
            
            for feature, value in contributions[:10]:
                impact = "↑ Increases Risk" if float(value) > 0 else "↓ Decreases Risk"
                st.write(f"**{feature.replace('_', ' ').title()}**: {float(value):.4f} → {impact}")

st.caption("PhishHunter • End-to-End Machine Learning Project")