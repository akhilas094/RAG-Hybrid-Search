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
- SQLAlchemy
- Psycopg2
- Python-dotenv
- Uvicorn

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

## Planned Core Features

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
│   │   ├── api/
│   │   ├── core/
│   │   │   └── config.py
│   │   ├── database/
│   │   │   └── connection.py
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   └── __init__.py
│
├── data/
├── evaluation/
├── frontend/
├── .env.example
├── .gitignore
├── README.md
├── PROJECT_STATUS.md
└── requirements.txt
```
## Development Status

- [x] Python environment setup
- [x] Virtual environment creation
- [x] Git initialization
- [x] GitHub repository creation
- [x] Initial project documentation
- [x] FastAPI backend setup
- [x] Root API endpoint testing
- [x] PostgreSQL installation
- [x] PostgreSQL database creation
- [x] Environment configuration
- [x] SQLAlchemy database connection
- [x] PostgreSQL integration testing
- [ ] Database models and tables
- [ ] Document ingestion
- [ ] Text chunking
- [ ] Chunk deduplication
- [ ] Embedding generation
- [ ] ChromaDB integration
- [ ] BM25 retrieval
- [ ] Hybrid search with RRF
- [ ] Cross-encoder reranking
- [ ] LLM answer generation
- [ ] Source citations
- [ ] Citation verification
- [ ] Confidence scoring
- [ ] React frontend
- [ ] RAGAS evaluation
- [ ] Deployment


## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/akhilas094/RAG-Hybrid-Search.git
cd RAG-Hybrid-Search
```

### 2. Create a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

- Install PostgreSQL and pgAdmin 4.
- Create a database named `rag_db`.
- Copy `.env.example` to `.env`.
- Configure the database credentials.

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=rag_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Never commit the private `.env` file to GitHub.

### 5. Start the FastAPI backend

```bash
python -m uvicorn backend.app.main:app --reload
```

### 6. Access the application

- Root API: http://127.0.0.1:8000/
- Swagger Documentation: http://127.0.0.1:8000/docs
- Database Test: http://127.0.0.1:8000/db-test
## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Root API endpoint |
| GET | /db-test | PostgreSQL connection test |
| GET | /docs | Swagger API documentation |

### Database Connection Status

PostgreSQL connectivity has been successfully
tested through the FastAPI database test endpoint,
returning HTTP 200 OK.



## Author

Developed as a full-stack AI project.
