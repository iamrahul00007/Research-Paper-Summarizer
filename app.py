from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate, load_prompt

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.8-flash", temperature=0.7)

st.header("Research Paper Summarizer")

paper_input = st.selectbox(
    "Select a paper to summarize", 
    ["Attention is All You Need", "Word2Vec", "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding", "GPT-3: Language Models are Few-Shot Learners", "Transformers: A Novel Neural Network Architecture for Language Representation", "ImageNet Classification with Deep CNNs", "YOLO: Real-Time Object Detection", "ResNet: Deep Residual Learning for Image Recognition", "GANs: Generative Adversarial Networks", "VAE: Variational Autoencoders"]
    )
style_input = st.selectbox(
    "Select a style for the summary",
    ["Beginner_friendly", "formal", "Code-Oriented", "Mathematical", "Humorous", "Concise"]
    )
length_input = st.selectbox(
    "Select a length for the summary",
    ["Short", "Medium", "Long"]
    )

# Template Creation

template = load_prompt('template.json')

# Placeholder for the generated prompt
# generated_prompt = template.invoke(
#     {
#         "paper": paper_input,
#         "style": style_input,
#         "length": length_input,
#     }
# )

if st.button("Submit"):
    chain = template | model
    
    model_response = chain.invoke({
            "paper": paper_input,
            "style": style_input,
            "length": length_input,
        })

    st.write(model_response.text)