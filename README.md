# 🤖 Data Science Expert Assistant

An AI-powered chatbot built using **Streamlit and Groq API** that helps users understand and explore concepts related to Data Science, Python, SQL, Statistics, Machine Learning, Deep Learning, NLP, and Generative AI.

The application uses a Large Language Model (LLM) to provide simple explanations, practical examples, Python code, and step-by-step guidance for technical questions.

## 🚀 Features

- **AI-Powered Assistance:** Get answers to Data Science and Machine Learning-related questions.
- **Simple Explanations:** Understand complex technical concepts in beginner-friendly language.
- **Python Code Examples:** Get practical Python code and implementation guidance.
- **Machine Learning Guidance:** Learn algorithms, working principles, hyperparameters, evaluation metrics, and model selection.
- **Deep Learning & NLP:** Explore neural networks, NLP techniques, LSTMs, Transformers, and Generative AI.
- **Interactive Chat Interface:** Communicate with the AI assistant through a conversational interface.
- **Chat History:** Maintains conversation history during the Streamlit session.
- **Domain-Specific Responses:** Restricts responses to Data Science and related technical domains.
- **Secure API Key Management:** Stores the Groq API key using Streamlit secrets.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application development |
| Groq API | LLM API integration |
| Groq Python SDK | Communication with Groq models |
| GPT-OSS-120B | Large Language Model |

## 🏗️ Application Architecture

1. User enters a question through the Streamlit chat interface.
2. The application stores the user's message in Streamlit session state.
3. A predefined system prompt provides instructions and defines the assistant's role.
4. The conversation history is passed to the Groq API.
5. The GPT-OSS-120B model processes the conversation.
6. The generated response is displayed in the chat interface.
7. Both user and assistant messages are maintained in the session history.

## 📂 Project Structure

```text
Data-Science-Expert-Assistant/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Project dependencies
├── .gitignore             # Files excluded from Git
├── .streamlit/
│   └── secrets.toml        # API key configuration
│
└── README.md              # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd Data-Science-Expert-Assistant
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API Key

- Create an account on [Groq Console](https://console.groq.com/).
- Generate your Groq API key.
- Create a `.streamlit` folder in the project directory.
- Inside it, create a file named `secrets.toml`.

Add the following configuration:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

**Important:** Never upload your API key or `secrets.toml` file to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 📦 Requirements

Create a `requirements.txt` file with the following dependencies:

```text
streamlit
groq
```

## 💡 Example Questions

Users can ask questions such as:

- What is the difference between supervised and unsupervised learning?
- Explain the working principle of Random Forest.
- What is the difference between precision and recall?
- Explain PCA with a practical example.
- What is the difference between RNN, LSTM, and GRU?
- Explain attention mechanisms in Transformers.
- How does Retrieval-Augmented Generation (RAG) work?
- Write Python code for handling missing values using Pandas.
- Explain SQL joins with examples.

## 🔮 Future Enhancements

- Add support for uploading CSV and PDF files.
- Implement data analysis and visualization capabilities.
- Add code execution functionality.
- Integrate conversation export and download options.
- Add support for multiple LLM models.
- Implement user authentication and persistent chat history.

## 👩‍💻 Author

**Prathiba Nalla**

B.Tech in Computer Science and Engineering (2025)

**Areas of Interest:** Data Science | Machine Learning | Deep Learning | NLP | Generative AI

---

⭐ If you find this project useful, consider giving the repository a star!
