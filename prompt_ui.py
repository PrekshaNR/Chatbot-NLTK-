from langchain_core.prompts import PromptTemplate,load_prompt
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import os
import streamlit as st
load_dotenv()

os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash",temperature=0.7)
# result=model.invoke("What is the capital of USA")
# print(result.content)
st.header("Research Paper")
template=load_prompt('template.json')
paper_input=st.selectbox("Select the research paper",["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"])
style_input=st.selectbox("Select the summarization style",["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"])
length_input=st.selectbox("Select the length of summary",["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"])
if st.button("Summarize"):
    chain=template|model
    result=chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.content)