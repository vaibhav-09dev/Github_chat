Git Chat – AI-Powered GitHub Repository Assistant

An intelligent RAG-based (Retrieval-Augmented Generation) system that allows users to chat with any GitHub repository and understand its codebase instantly.

🔥 Features
📦 Repo Ingestion – Clone and process any GitHub repository
🧠 Semantic Search – Uses embeddings to understand code context
🔍 Hybrid Retrieval – Combines vector search + keyword matching
⚡ Reranking – Improves answer quality using cross-encoder models
💬 Conversational Chat – Maintains chat history for context-aware answers
🌊 Streaming Responses – Real-time AI responses (like ChatGPT)
🧩 Modular Architecture – Clean backend + frontend separation
🧠 How It Works
Repo Ingestion
Clone GitHub repo
Split code into chunks
Generate embeddings
Storage
Store embeddings in vector DB (Pinecone)
Query Flow
User asks a question
Retrieve relevant chunks
Rerank results
Build context
Generate answer using LLM (Groq / Ollama)
🏗️ Tech Stack
Backend
FastAPI
Pinecone (Vector DB)
Sentence Transformers (Embeddings)
Cross-Encoder (Reranking)
Groq / Ollama (LLM)
Frontend
Next.js (React)
Tailwind CSS (optional UI)
Streaming API integration

Project Structure
git_chat/
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   │   ├── chat.py
│   │   │   ├── ingest.py
│   │   │
│   │   ├── services/
│   │   │   ├── loader.py
│   │   │   ├── chunker.py
│   │   │   ├── retriver.py
│   │   │   ├── reranker.py
│   │   │   ├── context.py
│   │   │   ├── generator.py
│   │   │   ├── config.py
│   │   │
│   │   ├── main.py
│
├── frontend/
│   ├── app/
│   ├── components/
│   │   ├── ChatBox.jsx
│   │   ├── RepoInput.jsx
│   │
│   ├── lib/
│   │   ├── api.js
│
├── .env.example
├── README.md
