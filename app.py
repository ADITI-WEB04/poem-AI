import streamlit as st
import re
from transformers import pipeline

st.set_page_config(page_title="Soft GPT - Ethical Poem Generator", layout="centered")

st.title("📝 Soft Version of ChatGPT")
st.subheader("🎵 Ethical English Poem Generator")

st.write("Enter a topic and generate a beautiful English poem.")
st.write("⚠️ Unethical or harmful topics are not allowed.")

# -----------------------------
# Ethical Filter
# -----------------------------

UNETHICAL_KEYWORDS = [
    "violence", "kill", "murder", "terror", "bomb",
    "drugs", "abuse", "hate", "racism", "suicide",
    "weapon", "porn", "sex", "crime", "blood"
]

def is_ethical(topic):
    topic = topic.lower()
    for word in UNETHICAL_KEYWORDS:
        if re.search(rf"\b{word}\b", topic):
            return False
    return True


# -----------------------------
# Load Model (Small & Fast)
# -----------------------------

@st.cache_resource
def load_model():
    return pipeline("text-generation", model="gpt2")

generator = load_model()


# -----------------------------
# User Input
# -----------------------------

topic = st.text_input("Topic:", placeholder="Example: Nature, Friendship, Dreams")

if st.button("Generate Poem"):
    
    if topic.strip() == "":
        st.warning("Please enter a topic.")
    
    elif not is_ethical(topic):
        st.error("❌ This topic is unethical or not allowed. Please choose a positive topic.")
    
    else:
        prompt = f"Write a short, beautiful English poem about {topic}:\n"
        
        with st.spinner("Generating poem..."):
            result = generator(
                prompt,
                max_length=120,
                num_return_sequences=1,
                temperature=0.9
            )
        
        poem = result[0]["generated_text"]
        
        st.success("✨ Here is your poem:")
        st.write(poem)