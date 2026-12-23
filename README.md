
# RAG Hybrid Search

## RAG Pipeline with Hybrid Search Over Internal Documents

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![React](https://img.shields.io/badge/React-Frontend-61DAFB)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-336791)
![ChromaDB](https://img.shields.io/badge/ChromaDB-VectorDB-orange)
![Status](https://img.shields.io/badge/Status-In%20Development-yellow)

## Project Overview

RAG Hybrid Search is an intelligent Retrieval-Augmented Generation (RAG) system designed to retrieve relevant information from internal documents and generate accurate, context-aware answers.

The project combines dense vector search and BM25 keyword search using Reciprocal Rank Fusion (RRF), followed by Cross-Encoder reranking to improve retrieval relevance.

The system is designed to support multiple document formats, configurable chunking strategies, verified citations, confidence scoring and automated evaluation.

When retrieval confidence is insufficient, the system will abstain from answering instead of generating unsupported information.

This project is being developed as an MCA final-year major project.

---

## Project Objectives

- Develop an intelligent document question-answering system.
- Support multiple document formats.
- Implement multiple document chunking strategies.
- Combine semantic and keyword-based retrieval.
- Improve retrieval accuracy using reranking.
- Generate answers with inline source citations.
- Verify citations using an LLM-based evaluator.
- Calculate answer confidence scores.
- Reduce unsupported AI-generated responses.
- Evaluate RAG performance using measurable metrics.
- Provide a responsive and user-friendly interface.

---

## Planned Features

### User Management

- User registration and authentication
- Secure password storage
- User-specific document management
- Query history management

### Document Processing

- PDF document support
- TXT document support
- Markdown document support
- HTML document support
- Automatic text extraction
- Text preprocessing
- Document metadata management
- Document processing status tracking

### Advanced Chunking

- Fixed-size chunking
- Structure-aware chunking
- Semantic chunking
- Exact duplicate detection
- Near-duplicate chunk detection
- Chunk metadata management

### Hybrid Retrieval

- Dense vector search
- BM25 keyword search
- Reciprocal Rank Fusion
- Cross-Encoder reranking
- Configurable top-k retrieval
- Retrieval strategy comparison

### Intelligent Answer Generation

- Context-aware LLM responses
- Inline source citations
- Citation verification
- Composite confidence scoring
- Low-confidence answer abstention
- Response time tracking

### Evaluation and Analytics

- Answer correctness
- Faithfulness
- Retrieval relevance
- Citation accuracy
- Overall evaluation score
- Chunking strategy comparison
- Retrieval strategy comparison
- Performance evaluation dashboard

---

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React.js |
| Backend | Python, FastAPI |
| Relational Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database Driver | psycopg2-binary |
| Database Management | pgAdmin 4 |
| Database Migrations | Alembic |
| Vector Database | ChromaDB |
| AI Framework | LangChain |
| Embedding Model | Sentence Transformers |
| Keyword Retrieval | BM25 |
| Rank Fusion | Reciprocal Rank Fusion |
| Reranking | Cross-Encoder |
| Evaluation | RAGAS |
| API Documentation | Swagger UI |
| Version Control | Git and GitHub |
| Containerization | Docker |
| IDE | Visual Studio Code |

FastAPI, PostgreSQL and SQLAlchemy are currently implemented. The remaining AI, frontend, migration and deployment components are planned or pending integration.

---

## Proposed System Architecture

```mermaid
flowchart TD
    A[React Frontend] --> B[FastAPI Backend]

    B --> C[Document Upload]
    C --> D[Text Extraction]
    D --> E[Text Preprocessing]
    E --> F[Document Chunking]
    F --> G[Duplicate Detection]

    G --> H[PostgreSQL]
    G --> I[Embedding Generation]
    I --> J[ChromaDB]

    B --> K[User Question]
    K --> L[Dense Vector Search]
    K --> M[BM25 Keyword Search]

    J --> L
    H --> M

    L --> N[Reciprocal Rank Fusion]
    M --> N

    N --> O[Cross-Encoder Reranking]
    O --> P[Context Construction]
    P --> Q[LLM Answer Generation]

    Q --> R[Citation Verification]
    R --> S[Confidence Scoring]

    S --> T{Sufficient Confidence?}

    T -->|Yes| U[Answer with Citations]
    T -->|No| V[Abstain from Answering]

    U --> W[RAG Evaluation]
    V --> W

    W --> H
```

---

## System Workflow

1. The user uploads internal documents.
2. The backend validates and processes the documents.
3. Text is extracted and divided into smaller chunks.
4. Duplicate and near-duplicate chunks are identified.
5. Document metadata and chunks are stored in PostgreSQL.
6. Embeddings are generated and stored in ChromaDB.
7. The user submits a question.
8. Dense vector search and BM25 retrieve relevant chunks.
9. Reciprocal Rank Fusion combines retrieval results.
10. A Cross-Encoder reranks the retrieved chunks.
11. Relevant context is passed to the LLM.
12. The LLM generates an answer with source citations.
13. Citations are verified and confidence is calculated.
14. Low-confidence responses are rejected or abstained.
15. Evaluation metrics are calculated and stored.

This workflow represents the intended complete system.

---

## Database Architecture

PostgreSQL is used to store structured application data, including users, documents, chunks, questions, answers, citations and evaluation results.

ChromaDB will be used to store vector embeddings for semantic retrieval.

### Database Tables

| Table | Description | Status |
|---|---|---|
| users | Stores user information | Created |
| documents | Stores uploaded document metadata | Created |
| document_chunks | Stores extracted text chunks | Created |
| queries | Stores user questions and retrieval settings | Created |
| answers | Stores generated answers and confidence scores | Created |
| citations | Stores source references and verification results | Created |
| evaluation_results | Stores RAG evaluation metrics | Created |

### Database Migration Management

Alembic is used to manage database schema changes.

- Uses the existing SQLAlchemy database configuration.
- Loads database credentials through environment variables.
- Supports initial schema creation and future migrations.
- Tracks migration revisions using alembic_version.
- Initial migration tested using a temporary database.
- Existing database synchronized using a migration baseline.


### Entity Relationship Diagram

```mermaid
erDiagram
    USERS ||--o{ DOCUMENTS : uploads
    USERS ||--o{ QUERIES : submits
    DOCUMENTS ||--o{ DOCUMENT_CHUNKS : contains
    QUERIES ||--o{ ANSWERS : generates
    ANSWERS ||--o{ CITATIONS : includes
    DOCUMENT_CHUNKS ||--o{ CITATIONS : supports
    ANSWERS ||--o{ EVALUATION_RESULTS : evaluated_by
```

### Database Relationships

- One user can upload multiple documents.
- One document can contain multiple document chunks.
- One user can submit multiple queries.
- One query can generate multiple answers.
- One answer can contain multiple citations.
- One document chunk can support multiple citations.
- One answer can have multiple evaluation results.

All seven foreign key relationships have been verified using PostgreSQL and pgAdmin 4.

---

## Current Project Structure

```text
RAG_Hybrid_Search/
│
├── backend/
│   ├── __init__.py
│   │
│   └── app/
│       ├── __init__.py
│       ├── main.py
│       │
│       ├── api/
│       │   └── __init__.py
│       │
│       ├── core/
│       │   ├── __init__.py
│       │   └── config.py
│       │
│       ├── database/
│       │   ├── __init__.py
│       │   ├── base.py
│       │   ├── connection.py
│       │   └── init_db.py
│       │
│       ├── models/
│       │   ├── __init__.py
│       │   ├── user.py
│       │   ├── document.py
│       │   ├── chunk.py
│       │   ├── query.py
│       │   ├── answer.py
│       │   ├── citation.py
│       │   └── evaluation.py
│       │
│       ├── schemas/
│       │   └── __init__.py
│       │
│       └── services/
│           └── __init__.py
│
├── venv/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── PROJECT_STATUS.md
└── README.md
```

The structure shows the current backend and configuration files. Additional frontend, migration and AI service directories will be added during development.

The local virtual environment and private .env file are excluded from version control.

---

## Installation and Setup

### Prerequisites

- Python 3.12
- PostgreSQL
- pgAdmin 4
- Git
- Visual Studio Code

Node.js and npm will be required during frontend development.

### 1. Clone the Repository

```bash
git clone https://github.com/akhilas094/RAG-Hybrid-Search.git
```

```bash
cd RAG-Hybrid-Search
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source venv/bin/activate
```

### 4. Upgrade pip

```bash
python -m pip install --upgrade pip
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

If the full requirements file produces dependency conflicts, resolve the package versions before installing the remaining AI components.

### 6. Configure PostgreSQL

Open pgAdmin 4 and create a PostgreSQL database named:

```text
rag_db
```

### 7. Configure Environment Variables

Create a .env file in the project root using .env.example as a reference.

Example database configuration:

```env
DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/rag_db
```

Replace YOUR_PASSWORD with your local PostgreSQL password and adjust the username or port if required.

Never commit the actual .env file or database credentials to GitHub.

### 8. Initialize Database Tables

Run the following command from the project root:

```bash
python -m backend.app.database.init_db
```

Expected output:

```text
Database tables created successfully!
```

### 9. Run the FastAPI Backend

```bash
uvicorn backend.app.main:app --reload
```

The backend will be available at:

http://127.0.0.1:8000

### 10. Access API Documentation

Swagger UI:

http://127.0.0.1:8000/docs

ReDoc:

http://127.0.0.1:8000/redoc

---

## Current API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Root API endpoint |
| GET | /health | Application health check |
| GET | /db-test | PostgreSQL connection test |
| GET | /docs | Swagger API documentation |
| GET | /redoc | ReDoc API documentation |
| POST | /documents/upload | Upload and validate documents |
|POST /documents/{document_id}/extract
| POST | /documents/{document_id}/extract | Extract document text and update processing status |
| POST | /documents/{document_id}/chunk | Generate fixed-size document chunks |
| POST | /documents/{document_id}/chunk | Generate chunks using the selected chunking strategy |
| POST | /documents/{document_id}/chunk | Generate and deduplicate document chunks |
| POST | /documents/{document_id}/chunk | Generate, deduplicate and store document chunks |
Additional APIs for authentication, document processing, hybrid retrieval, answer generation and evaluation will be implemented in upcoming phases.

---

## Evaluation Strategy

The system will be evaluated using a manually prepared golden question-answer dataset and automated evaluation techniques.

### Evaluation Metrics

| Metric | Description |
|---|---|
| Correctness | Accuracy of the generated answer |
| Faithfulness | Support provided by retrieved context |
| Retrieval Relevance | Relevance of retrieved document chunks |
| Citation Accuracy | Correctness of source citations |
| Overall Score | Combined evaluation performance |
| Response Time | Time required to generate a response |

The evaluation module will compare:

- Fixed-size chunking
- Structure-aware chunking
- Semantic chunking
- Dense-only retrieval
- BM25-only retrieval
- Hybrid retrieval
- Retrieval with Cross-Encoder reranking
- Retrieval without reranking

RAGAS and additional custom evaluation logic will be used to measure system performance.

---

## Development Roadmap

| Phase | Description | Status |
|---|---|---|
| Phase 1 | Initial Project Setup | Completed |
| Phase 2 | FastAPI Backend Setup | Completed |
| Phase 3 | PostgreSQL Integration | Completed |
| Phase 4 | Database Models and Migrations | Completed |
| Phase 5 | Document Processing | In Progress |
| Phase 6 | Embeddings and Vector Search | Pending |
| Phase 7 | Hybrid Search and Reranking | Pending |
| Phase 8 | RAG Answer Generation | Pending |
| Phase 9 | React Frontend Development | Pending |
| Phase 10 | Evaluation, Testing and Deployment | Pending |

---

## Current Development Status

The project has successfully completed:

- Initial project setup
- Python virtual environment configuration
- Git and GitHub repository setup
- FastAPI backend initialization
- Swagger API documentation
- PostgreSQL database integration
- SQLAlchemy configuration
- Database connection testing
- Creation of all seven database models
- Creation of all seven PostgreSQL tables
- Verification of all seven foreign key relationships
- Document upload API implementation
- Local document storage
- PDF, TXT, Markdown and HTML extension support
- Maximum file size validation (10 MB)
- UUID-based file naming
- Successful document upload testing using Swagger UI
- PostgreSQL document metadata integration
- User existence validation
- Document metadata verification using pgAdmin
- Database rollback and file cleanup implementation
- Multi-format document text extraction
- PDF page number preservation
- Markdown and HTML text conversion
- FastAPI text extraction endpoint
- Document path validation
- Document processing status management
- PostgreSQL extraction status verification
- Fixed-size document chunking
- Configurable chunk size and overlap
- Sequential chunk indexing
- Page number preservation
- Chunking configuration validation
- FastAPI chunking endpoint
- PostgreSQL chunking status verification
- Structure-aware document chunking
- Paragraph and sentence-based splitting
- Configurable maximum chunk size
- Chunking strategy selection
- Fixed-size and structure-aware API integration
- Sentence Transformers embedding service
- all-MiniLM-L6-v2 pretrained embedding model
- 384-dimensional normalized embeddings
- Semantic document chunking
- Cosine similarity-based sentence grouping
- Configurable similarity threshold
- Fixed-size, structure-aware and semantic chunking
- Unified chunking strategy selection API
- SHA-256 content hashing
- Exact duplicate detection
- Semantic near-duplicate detection
- Cosine similarity-based duplicate comparison
- Configurable duplicate similarity threshold
- Original source metadata preservation
- Automatic chunk reindexing
- Deduplication mode selection (none, exact, near)
- FastAPI chunking and deduplication integration
- PostgreSQL document status verification
- Permanent PostgreSQL document chunk storage
- JSONB-based source metadata storage
- Alembic database schema migration
- Strategy-based chunk replacement
- SHA-256 content hash persistence
- Duplicate database record prevention
- Document processing status management
- FastAPI chunk storage integration
- Verified storage of all three chunking strategies

### Current Milestone

Database model development and migration preparation.

### Next Milestone

Configure Alembic database migrations and begin document processing.

For detailed development progress, refer to:

[PROJECT_STATUS.md](PROJECT_STATUS.md)

---

## Security Considerations

- Keep database credentials in environment variables.
- Exclude sensitive configuration files from GitHub.
- Implement secure password hashing.
- Implement authentication and authorization.
- Validate uploaded documents.
- Restrict access to user-owned documents.
- Prevent unauthorized access to retrieved information.
- Verify generated answers against source documents.

These security measures will be implemented and tested throughout development.

---

## Expected Outcome

A reliable and measurable Retrieval-Augmented Generation system that combines semantic and keyword-based retrieval to generate context-aware answers from internal documents.

The completed system will provide verified citations, confidence scores, configurable retrieval strategies and evaluation results through a responsive web application.

---

## Future Enhancements

- Support additional document formats
- Conversational RAG
- Advanced document access control
- Multi-language document retrieval
- Multiple LLM provider support
- Streaming answer generation
- Advanced retrieval analytics
- Scalable cloud deployment

---

## GitHub Repository

https://github.com/akhilas094/RAG-Hybrid-Search

---

## Project Status

Currently under active development as an MCA final-year major project.

**Last Updated:** December 12, 2026
