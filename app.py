
import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="Data Science Expert Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Data Science Expert Assistant")
st.write("Ask questions about Python, SQL, Statistics, Machine Learning, Deep Learning, NLP and GenAI.")

# Read API key securely
groq_api_key = st.secrets.get("GROQ_API_KEY")

if not groq_api_key:
    st.error("Groq API key is not configured.")
    st.stop()

# Create Groq client
client = Groq(api_key=groq_api_key)

# System prompt
system_prompt = """
You are an expert Data Scientist and Machine Learning Engineer.

Explain technical concepts in simple language.
Guide users through algorithms, intuition, hyperparameters,
working principles, evaluation metrics and model selection.

Explain feature scaling, assumptions, outliers, limitations,
advantages and disadvantages.

Provide practical examples and Python code.
Explain user queries step by step.

Answer only questions related to Data Science, Python, SQL,
Statistics, Machine Learning, Deep Learning, NLP and GenAI.

If a question is unrelated to these domains, politely explain
that you can only answer Data Science-related questions.
"""

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept a new question
prompt = st.chat_input("Ask your Data Science question...")

if prompt:
    # Display and store user question
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Prepare conversation for Groq
    messages = [
        {"role": "system", "content": system_prompt}
    ] + st.session_state.messages

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=messages,
                    temperature=1,
                    max_completion_tokens=2048,
                    top_p=1,
                    reasoning_effort="medium"
                )

                answer = response.choices[0].message.content
                st.markdown(answer)

                # Store assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Error generating response: {e}")

