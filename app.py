import streamlit as st
import re
import os

# Page config
st.set_page_config(
    page_title="LinkedIn Post Generator",
    page_icon="💼",
    layout="centered",
)

# Custom CSS
st.markdown("""
<style>
.hero {
    background: linear-gradient(135deg, #0a66c2 0%, #004182 100%);
    border-radius: 16px;
    padding: 2rem;
    margin-bottom: 2rem;
    color: white;
    text-align: center;
}

.card {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1rem;
}

.card-title {
    color: #0a66c2;
    font-weight: bold;
    margin-bottom: 10px;
}

#MainMenu, footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


def save_post(post: str, topic: str):
    safe_name = re.sub(r'[^a-zA-Z0-9_]', '_', topic.strip())
    filename = f"LINKEDIN_POST_{safe_name}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(post)

    return filename


# Header
st.markdown("""
<div class="hero">
<h1>💼 LinkedIn Post Generator</h1>
<p>Fill in the details below and let AI craft your next viral post.</p>
</div>
""", unsafe_allow_html=True)

# Input Form
topic = st.text_input(
    "Topic",
    placeholder="e.g. Why every developer should learn system design"
)

tone = st.selectbox(
    "Tone",
    [
        "Professional",
        "Conversational",
        "Inspirational",
        "Educational",
        "Storytelling"
    ]
)

if st.button("Generate Post"):
    st.success("Generate button clicked!")
    st.write(f"Topic: {topic}")
    st.write(f"Tone: {tone}")