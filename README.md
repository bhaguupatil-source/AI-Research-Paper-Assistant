# 📚 AI Research Paper Assistant using RAG, Groq & Tavily

## 🚀 Project Overview

AI Research Paper Assistant is an end-to-end Generative AI application that allows users to upload research papers in PDF format, ask questions, generate summaries, identify research gaps, and retrieve the latest information from the web.

The project uses Retrieval-Augmented Generation (RAG) with FAISS Vector Database, Sentence Transformers, Groq LLM, and Tavily Search to provide intelligent answers from uploaded research papers.

---

## 🎯 Features

### 📄 PDF Upload & Processing

* Upload research papers in PDF format
* Extract text automatically
* Handle multi-page documents

### 🔍 Semantic Search

* Convert document text into embeddings
* Store embeddings in FAISS Vector Database
* Retrieve relevant content using similarity search

### 🤖 Research Paper Q&A

* Ask questions about uploaded papers
* Get context-aware answers using RAG
* Combine document knowledge with web search

### 🌐 Web Search Integration

* Retrieve latest information using Tavily Search
* Enhance answers with real-time research insights

### 📝 Research Paper Summarization

Generate:

* Objective
* Methodology
* Results
* Conclusion

### 🔬 Research Gap Detection

Identify:

* Limitations
* Future Scope
* Research Opportunities

### 📚 Citation Support

Generate:

* APA Citations
* MLA Citations
* IEEE Citations

---

## 🏗️ Project Architecture

```text
Research Paper PDF
        │
        ▼
Text Extraction (PyPDF)
        │
        ▼
Text Chunking
        │
        ▼
Sentence Transformers
        │
        ▼
FAISS Vector Store
        │
        ▼
User Question
        │
 ┌──────┴──────┐
 ▼             ▼
FAISS Search   Tavily Search
 │             │
 └──────┬──────┘
        ▼
     Groq LLM
        ▼
   Final Answer
```

---

## 🛠️ Tech Stack

### Programming Language

* Python

### Frontend

* Streamlit

### LLM

* Groq (Llama 3.3 70B Versatile)

### Web Search

* Tavily Search API

### Vector Database

* FAISS

### Embedding Model

* Sentence Transformers (all-MiniLM-L6-v2)

### Document Processing

* PyPDF

### Framework

* LangChain

### Environment Variables

* Python Dotenv

---

## 📂 Project Structure

```text
AI_Research_Paper_Assistant/
│
├── app.py
├── answer.py
├── llm.py
├── config.py
├── .env
├── requirements.txt
├── README.md
│
├── data/
│   ├── paper1.pdf
│   ├── paper2.pdf
│   └── paper3.pdf
│
└── vector_store/
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/AI_Research_Paper_Assistant.git

cd AI_Research_Paper_Assistant
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 API Keys Setup

### Groq API Key

Create an account and generate an API key:

https://console.groq.com/keys

### Tavily API Key

Create an account and generate an API key:

https://app.tavily.com/home

---

## 📝 Create .env File

```env
GROQ_API_KEY=your_groq_api_key

TAVILY_API_KEY=your_tavily_api_key
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

Application URL:

```text
http://localhost:8501
```

---

## 📖 How It Works

### Step 1

Upload a PDF research paper.

### Step 2

Text is extracted from the PDF.

### Step 3

The text is divided into smaller chunks.

### Step 4

Chunks are converted into vector embeddings.

### Step 5

Embeddings are stored in FAISS.

### Step 6

User asks a question.

### Step 7

Relevant chunks are retrieved using similarity search.

### Step 8

Latest information is fetched using Tavily Search.

### Step 9

Groq LLM generates a final answer using:

* PDF Context
* Web Context
* User Question

### Step 10

Answer is displayed in Streamlit.

---

## 💡 Example Questions

* What is the objective of this research paper?
* Summarize the methodology used.
* What are the key findings?
* What limitations are discussed?
* What future research opportunities exist?
* Compare this paper with recent studies.

---

## 🔮 Future Enhancements

* Multi-PDF Chat
* Chat History
* Research Gap Detection
* Literature Review Generator
* Citation Generator
* Research Recommendation Engine
* Knowledge Graph Generation
* User Authentication
* Database Integration
* Export Answers to PDF

---

## 📈 Skills Demonstrated

* Python Programming
* Data Science
* Natural Language Processing (NLP)
* Machine Learning Concepts
* Deep Learning Embeddings
* Generative AI
* Retrieval-Augmented Generation (RAG)
* LangChain
* FAISS Vector Database
* Groq API Integration
* Tavily Search Integration
* Streamlit Development
* API Handling
* Vector Search

---

## 🎓 Resume Description

Developed an AI-powered Research Paper Assistant using Python, Groq, Tavily, FAISS, and Streamlit. Implemented Retrieval-Augmented Generation (RAG) for semantic search and question answering over research papers. Integrated real-time web search to enhance responses with current information. Built features including PDF processing, document summarization, research gap analysis, and citation generation.

---

## 👩‍💻 Author

Bhagyashri Vitthal Patil

Python Developer | Data Science | Machine Learning | Deep Learning | Generative AI

### GitHub

https://github.com/bhaguupatil-source

### LinkedIn

Add your LinkedIn profile URL here.
