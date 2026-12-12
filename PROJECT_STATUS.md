
# RAG Hybrid Search – Project Status

## Project Overview

A full-stack Retrieval-Augmented Generation application that allows users to upload internal documents and retrieve relevant information using hybrid search.

## Technology Stack

### Frontend
- React.js
- JavaScript
- HTML
- CSS

### Backend
- Python 3.12
- FastAPI
- LangChain

### Databases
- PostgreSQL – Relational database
- SQLAlchemy – ORM
- Psycopg2 – PostgreSQL driver
- ChromaDB – Vector database

### AI and Search
- Sentence Transformers
- BM25
- Hybrid Search
- Reciprocal Rank Fusion (RRF)
- Cross-Encoder Reranking
- LLM Integration

### Evaluation
- RAGAS

### Tools
- Git
- GitHub
- VS Code
- Postman
- pgAdmin 4

---

## Development Progress

### Phase 1: Initial Setup

- [x] Install Python 3.12.10
- [x] Create virtual environment
- [x] Create project folders
- [x] Configure .gitignore
- [x] Create requirements.txt
- [x] Initialize Git repository
- [x] Create GitHub repository
- [x] Create README.md
- [x] Create PROJECT_STATUS.md
- [x] Create .env.example

### Phase 2: Backend Development

- [x] Create FastAPI application
- [x] Configure backend structure
- [x] Create initial API endpoints
- [x] Test API using Swagger UI

### Phase 3: PostgreSQL Integration

- [x] Install PostgreSQL
- [x] Install pgAdmin 4
- [x] Create rag_db database
- [x] Install SQLAlchemy
- [x] Install psycopg2-binary
- [x] Configure private environment variables
- [x] Create core/config.py
- [x] Create database/connection.py
- [x] Connect PostgreSQL with FastAPI
- [x] Create /db-test endpoint
- [x] Verify database connection with HTTP 200 OK

### Phase 4: Database Models

- [x] Create SQLAlchemy Base
- [x] Create User model
- [x] Create database initialization script
- [x] Create users table
- [x] Verify users table in pgAdmin
- [x] Create Document model
- [x] Create documents table
- [x] Verify documents table in pgAdmin
- [x] Establish User-Document foreign key
- [ ] Create Document Chunk model
- [ ] Create Query model
- [ ] Create Answer model
- [ ] Create Citation model
- [ ] Create Evaluation model
- [ ] Verify all database relationships
- [ ] Configure database migrations

### Phase 5: Document Processing

- [ ] Implement document upload API
- [ ] TXT document loader
- [ ] PDF document loader
- [ ] Markdown document loader
- [ ] HTML document loader
- [ ] Implement text extraction
- [ ] Fixed-size chunking
- [ ] Structure-aware chunking
- [ ] Semantic chunking
- [ ] Implement chunk deduplication

### Phase 6: Vector Search

- [ ] Generate embeddings
- [ ] Configure ChromaDB
- [ ] Store document embeddings
- [ ] Implement semantic search

### Phase 7: Hybrid Search

- [ ] Implement BM25 retrieval
- [ ] Combine vector and keyword search
- [ ] Implement Reciprocal Rank Fusion
- [ ] Implement Cross-Encoder Reranking

### Phase 8: Answer Generation

- [ ] Integrate LLM
- [ ] Generate context-aware answers
- [ ] Implement source citations
- [ ] Implement citation verification
- [ ] Implement confidence scoring
- [ ] Handle insufficient-context queries

### Phase 9: Frontend Development

- [ ] Create React application
- [ ] Create responsive user interface
- [ ] Implement user registration and login
- [ ] Build document upload interface
- [ ] Build document management interface
- [ ] Build search interface
- [ ] Display generated answers
- [ ] Display source citations
- [ ] Display confidence scores
- [ ] Connect React with FastAPI

### Phase 10: Evaluation and Deployment

- [ ] Create golden question-answer dataset
- [ ] Integrate RAGAS
- [ ] Evaluate retrieval quality
- [ ] Evaluate answer correctness
- [ ] Evaluate faithfulness
- [ ] Evaluate citation accuracy
- [ ] Compare chunking strategies
- [ ] Compare dense-only and hybrid search
- [ ] Test complete application
- [ ] Configure Docker
- [ ] Deploy frontend
- [ ] Deploy backend
- [ ] Configure production database

---

## Current Status

**Completed:**
- Initial project setup
- GitHub configuration
- FastAPI backend initialization
- PostgreSQL database integration
- SQLAlchemy Base configuration
- User database model creation
- Users table creation and verification

**Current Phase:** Phase 4 – Database Models.
**Database Progress:** 2 out of 7 planned tables created.

**Next Task:** Create the Document Chunk model and establish its relationship with the documents table.

## Development Workflow

Each feature will follow this process:

1. Understand the requirement.
2. Implement the code.
3. Test the feature.
4. Fix errors.
5. Update project documentation.
6. Commit changes to Git.
7. Push changes to GitHub.
