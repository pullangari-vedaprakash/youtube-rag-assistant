# 🎥 YouTube RAG Assistant

An AI-powered YouTube video assistant built using RAG (Retrieval-Augmented Generation).

This application allows users to:
- 📺 Analyze YouTube videos
- 📝 Generate AI summaries
- 💬 Ask questions from video content
- 🔍 Retrieve context-aware answers using vector search

---

# 🚀 Features

- YouTube transcript extraction
- AI-generated video summaries
- Question answering using RAG
- FAISS vector database
- Semantic search with embeddings
- Fast LLM responses using Groq
- Modern Streamlit UI
- Dark mode interface

---

# 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| LLM | Groq Llama 3.1 |
| Vector Database | FAISS |
| Embeddings | Sentence Transformers |
| Transcript API | youtube-transcript-api |
| Text Processing | LangChain |
| Language | Python |

---

# 🧠 RAG Architecture

```text
YouTube URL
    ↓
Transcript Extraction
    ↓
Text Chunking
    ↓
Embeddings
    ↓
FAISS Vector Store
    ↓
Semantic Retrieval
    ↓
LLM Response Generation
```

---

# 📸 Application Screenshots

## 🏠 Main Interface

![Main UI](images/chat.png)

---

## 📝 AI Video Summary

![Summary](images/summary.png)

---

## 💬 Question Answering

![Chat](images/home.png)

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/pullangari-vedaprakash/youtube-rag-assistant.git

cd youtube-rag-assistant
```

---

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Add Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key
```

---

## 4. Run Application

```bash
streamlit run app.py
```

---

# 📦 Requirements

```txt
streamlit
youtube-transcript-api
langchain-text-splitters
langchain-community
sentence-transformers
faiss-cpu
python-dotenv
groq
```

---

# 🌐 Deployment

This project can be deployed easily on:

- Streamlit Cloud
- Render
- Hugging Face Spaces

---

# 📌 Example Questions

- What is this video about?
- Summarize the key points
- Who are the people mentioned?
- Explain the main topic
- What important insights were discussed?

---

# 🎯 Future Improvements

- Multi-video analysis
- Chat history
- PDF export
- Timestamp-based answers
- Voice input support
- Multilingual summaries

---

# 👨‍💻 Author

**Vedaprakash P**

Built as an AI Engineering / RAG portfolio project.

---

# ⭐ If you like this project

Give this repository a star on GitHub ⭐
