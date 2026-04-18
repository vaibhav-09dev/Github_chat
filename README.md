# 🚀 Git Chat – AI-Powered GitHub Repo Assistant

Git Chat is a **RAG-based (Retrieval-Augmented Generation)** system that allows you to **chat with any GitHub repository** and understand its codebase instantly.

---

## 🔥 Features

- 📦 Clone and ingest any GitHub repository
- 🧠 Semantic code understanding using embeddings
- 🔍 Hybrid search (vector + keyword)
- ⚡ Reranking using cross-encoder
- 💬 Context-aware chat (remembers conversation)
- 🌊 Streaming responses (real-time output)
- 🧩 Clean modular backend architecture

---

## 🧠 How It Works

### 1. Ingestion Pipeline
- Clone repo using Git
- Filter important files
- Chunk code into smaller pieces
- Generate embeddings

### 2. Storage
- Store embeddings in **Pinecone**

### 3. Query Pipeline
- User asks a question
- Retrieve relevant chunks
- Rerank results
- Build context
- Generate answer using LLM (Groq / Ollama)

---

## 🏗️ Tech Stack

### Backend
- FastAPI
- Pinecone (Vector DB)
- Sentence Transformers (Embeddings)
- Cross Encoder (Reranking)
- Groq / Ollama (LLM)

### Frontend
- Next.js (React)
- Axios
- Basic UI (Chat Interface)

---

## 📁 Project Structure
git_chat/
│
├── backend/
│ ├── app/
│ │ ├── routes/
│ │ │ ├── chat.py
│ │ │ ├── ingest.py
│ │ │
│ │ ├── services/
│ │ │ ├── loader.py
│ │ │ ├── chunker.py
│ │ │ ├── retriver.py
│ │ │ ├── reranker.py
│ │ │ ├── context.py
│ │ │ ├── generator.py
│ │ │ ├── config.py
│ │ │
│ │ ├── main.py
│
├── frontend/
│ ├── app/
│ ├── components/
│ │ ├── ChatBox.jsx
│ │ ├── RepoInput.jsx
│ │
│ ├── lib/
│ │ ├── api.js
│
├── .env
├── README.md
