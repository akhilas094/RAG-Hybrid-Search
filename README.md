# RAG Pipeline with Hybrid Search Over Internal Documents

A full-stack Retrieval-Augmented Generation (RAG) application that enables users to upload internal documents and retrieve accurate, context-aware answers using hybrid search.

## Project Overview

This project combines semantic vector search and traditional keyword-based retrieval to improve document search accuracy. It uses a React frontend, FastAPI backend, PostgreSQL database, and ChromaDB vector store.

## Technology Stack

### Frontend
- React.js
- JavaScript
- HTML5
- CSS3

### Backend
- Python 3.12
- FastAPI
- LangChain

### Databases
- PostgreSQL – Relational data and document metadata
- ChromaDB – Vector storage and similarity search

### AI and Search
- Sentence Transformers
- BM25 Keyword Search
- Hybrid Search
- Reciprocal Rank Fusion (RRF)
- Cross-Encoder Reranking
- Retrieval-Augmented Generation (RAG)

### Evaluation
- RAGAS

### Development Tools
- Git
- GitHub
- VS Code
- Postman

## Core Features

1. Multiple document format support (PDF, TXT, Markdown and HTML).
2. Document ingestion and text extraction.
3. Multiple text chunking strategies.
4. Semantic search using vector embeddings.
5. Keyword-based retrieval using BM25.
6. Hybrid search using Reciprocal Rank Fusion.
7. Cross-encoder reranking.
8. LLM-powered answer generation.
9. Source citations for generated answers.
10. Retrieval evaluation using RAGAS.

## System Architecture

React.js Frontend → FastAPI Backend → RAG Pipeline → Hybrid Retrieval → Reranking → LLM Response

PostgreSQL stores relational application data, while ChromaDB stores document embeddings for vector retrieval.

## Project Structure

```text
RAG_Hybrid_Search/
│
├── backend/
│   ├── app/
│   ├── requirements.txt
│   └── main.py
│
├── frontend/
│
├── documents/
│
├── .gitignore
├── README.md
├── PROJECT_STATUS.md
└── requirements.txt
```

*The structure will be expanded as development progresses.*

## Development Status

- [x] Python environment setup
- [x] Virtual environment creation
- [x] Git initialization
- [x] GitHub repository creation
- [x] Initial project documentation
- [ ] Backend development using FastAPI
- [ ] PostgreSQL integration
- [ ] Document ingestion
- [ ] Text chunking
- [ ] Embedding generation
- [ ] ChromaDB integration
- [ ] BM25 retrieval
- [ ] Hybrid search with RRF
- [ ] Cross-encoder reranking
- [ ] LLM answer generation
- [ ] Source citations
- [ ] React frontend
- [ ] RAGAS evaluation
- [ ] Deployment

## Installation

Installation and setup instructions will be added as the application components are implemented.

## Author

Developed as a full-stack AI project.
