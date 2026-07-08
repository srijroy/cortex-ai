# 🧠 Cortex AI

> **Adaptive AI Second Brain**
>
> An AI-powered personal knowledge system that remembers, organizes, and helps retrieve everything you learn.

---

## 📖 Overview

Cortex AI is a personal AI Second Brain designed to become an intelligent memory assistant.

Unlike a traditional chatbot, Cortex AI is built to:

- 📄 Read documents (PDF, DOCX, Markdown, etc.)
- 🧠 Store personal knowledge
- 🔍 Search information intelligently
- 💬 Answer questions using your own documents
- 📝 Summarize notes
- 🌐 Build a personal knowledge graph
- 📅 Assist with planning and learning
- 🤖 Become an adaptive AI assistant over time

This project is being built incrementally using modern software engineering principles and AI techniques.

---

# 🚀 Vision

Create a personal AI system capable of remembering everything you learn and helping you retrieve the right information at the right time.

Future capabilities include:

- Long-term memory
- Semantic search
- Retrieval-Augmented Generation (RAG)
- Knowledge Graphs
- Personalized recommendations
- AI Agents
- Voice interaction
- OCR
- Local and Cloud LLM support

---

# 🛠 Current Features

- ✅ Read PDF documents
- ✅ Extract text from every page
- ✅ Store extracted text in memory
- ✅ Modular PDF reader function
- ✅ Case-insensitive keyword search with text snippets

---

# 🗺 Roadmap

## Sprint 1 — Core Backend

- [x] Project setup
- [x] PDF ingestion
- [x] Text extraction
- [x] Keyword search
- [ ] Document indexing
- [ ] CLI interface
- [ ] LLM integration

---

## Sprint 2 — Backend API

- [ ] FastAPI
- [ ] REST API
- [ ] Document upload

---

## Sprint 3 — Frontend

- [ ] React
- [ ] Tailwind CSS
- [ ] Chat interface

---

## Sprint 4 — AI

- [ ] Embeddings
- [ ] Semantic Search
- [ ] RAG

---

## Sprint 5 — Memory

- [ ] Vector Database
- [ ] Knowledge Graph
- [ ] Long-term Memory

---

## Sprint 6 — Personal Assistant

- [ ] Planner
- [ ] Habit Tracking
- [ ] Calendar
- [ ] Study Assistant

---

# 📂 Project Structure

```text
cortex-ai/
│
├── data/
│   ├── documents/
│   ├── notes/
│   └── chats/
│
├── src/
│   ├── ingest.py
│   └── search.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙ Installation

Clone the repository

```bash
git clone <repository-url>
cd cortex-ai
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Running

Run the PDF ingestion module

```bash
python src/ingest.py
```

Run the keyword search module

```bash
python src/search.py
```

---

# 🧠 Technologies

### Current

- Python
- PyPDF
- pathlib

### Planned

- FastAPI
- React
- PostgreSQL
- ChromaDB
- OpenAI API
- Ollama
- LangChain / LlamaIndex
- Docker

---

# 🎯 Learning Goals

This project is being built as a long-term learning project to master:

- Software Engineering
- Python
- AI Engineering
- Retrieval-Augmented Generation (RAG)
- Embeddings
- Vector Databases
- LLM Applications
- Knowledge Graphs
- System Design

---

# 📌 Project Status

🚧 Under Active Development

**Current Sprint:** Sprint 1

### Completed

- ✅ PDF ingestion
- ✅ Text extraction
- ✅ Keyword search

### Next Milestone

➡ LLM-powered document questioning

---

# 👨‍💻 Author

**Srijan Roy**

B.Tech CSE (AI & ML)

VIT Bhopal University

---

# ⭐ Long-Term Vision

The ultimate goal of Cortex AI is to become a fully adaptive AI Second Brain capable of understanding, remembering, organizing, and assisting with every aspect of personal learning and productivity.