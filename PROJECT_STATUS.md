
# RAG Hybrid Search - Project Status

## Project Overview

**Project Name:** RAG Pipeline with Hybrid Search Over Internal Documents

**Project Type:** MCA Final Year Major Project

**Objective:** Develop a reliable Retrieval-Augmented Generation (RAG) system that retrieves information from internal documents using hybrid search and generates accurate answers with verified citations and confidence scores.

---

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js |
| Backend | Python, FastAPI |
| Relational Database | PostgreSQL |
| Database ORM | SQLAlchemy |
| Database Driver | psycopg2-binary |
| Database Management | pgAdmin 4 |
| Database Migrations | Alembic |
| Vector Database | ChromaDB |
| AI Framework | LangChain |
| Embeddings | Sentence Transformers |
| Keyword Search | BM25 |
| Rank Fusion | Reciprocal Rank Fusion |
| Reranking | Cross-Encoder |
| Evaluation | RAGAS |
| Version Control | Git and GitHub |
| Containerization | Docker |
| Development Environment | VS Code |

---

## Development Progress

### Phase 1: Initial Project Setup

**Status: Completed**

- [x] Install Python 3.12.10
- [x] Create project directory
- [x] Create Python virtual environment
- [x] Configure pip
- [x] Create initial project folder structure
- [x] Initialize Git repository
- [x] Create public GitHub repository
- [x] Create .gitignore
- [x] Create requirements.txt
- [x] Create README.md
- [x] Create PROJECT_STATUS.md
- [x] Create .env.example
- [x] Configure environment variables
- [x] Push initial project setup to GitHub

### Phase 2: FastAPI Backend Setup

**Status: Completed**

- [x] Create backend directory
- [x] Create application directory
- [x] Create API directory
- [x] Create core directory
- [x] Create database directory
- [x] Create models directory
- [x] Create schemas directory
- [x] Create services directory
- [x] Configure Python packages
- [x] Create main.py
- [x] Initialize FastAPI application
- [x] Configure root API endpoint
- [x] Configure health check endpoint
- [x] Test FastAPI server
- [x] Verify Swagger API documentation

### Phase 3: PostgreSQL Database Integration

**Status: Completed**

- [x] Install PostgreSQL
- [x] Install pgAdmin 4
- [x] Create rag_db database
- [x] Install SQLAlchemy
- [x] Install psycopg2-binary
- [x] Configure database environment variables
- [x] Create core/config.py
- [x] Create database/connection.py
- [x] Configure SQLAlchemy engine
- [x] Connect FastAPI with PostgreSQL
- [x] Create database testing endpoint
- [x] Verify database connection
- [x] Test database API endpoint
- [x] Push PostgreSQL integration to GitHub

### Phase 4: Database Models

**Status: Completed**

- [x] Create SQLAlchemy Base
- [x] Create database initialization script

#### User Model

- [x] Create user.py
- [x] Define User model
- [x] Create users table
- [x] Configure user primary key
- [x] Configure unique email field

#### Document Model

- [x] Create document.py
- [x] Define Document model
- [x] Create documents table
- [x] Configure document metadata
- [x] Establish User-Document foreign key

#### Document Chunk Model

- [x] Create chunk.py
- [x] Define DocumentChunk model
- [x] Create document_chunks table
- [x] Configure chunking strategy field
- [x] Configure content hash field
- [x] Configure embedding reference field
- [x] Establish Document-Chunk foreign key

#### Query Model

- [x] Create query.py
- [x] Define Query model
- [x] Create queries table
- [x] Configure retrieval method
- [x] Configure chunking strategy
- [x] Configure top-k retrieval field
- [x] Establish User-Query foreign key

#### Answer Model

- [x] Create answer.py
- [x] Define Answer model
- [x] Create answers table
- [x] Configure confidence score field
- [x] Configure LLM model field
- [x] Configure response time field
- [x] Configure abstention field
- [x] Establish Query-Answer foreign key

#### Citation Model

- [x] Create citation.py
- [x] Define Citation model
- [x] Create citations table
- [x] Configure citation numbering
- [x] Configure citation verification fields
- [x] Establish Answer-Citation foreign key
- [x] Establish Chunk-Citation foreign key

#### Evaluation Model

- [x] Create evaluation.py
- [x] Define EvaluationResult model
- [x] Create evaluation_results table
- [x] Configure correctness score
- [x] Configure faithfulness score
- [x] Configure retrieval relevance score
- [x] Configure citation accuracy score
- [x] Configure overall evaluation score
- [x] Establish Answer-Evaluation foreign key

#### Database Verification and Migrations

- [x] Register all seven database models
- [x] Create all seven PostgreSQL tables
- [x] Verify all seven database foreign keys
- [x] Verify check constraints
- [x] Verify unique constraints
- [x] Install Alembic
- [x] Initialize Alembic
- [x] Configure Alembic database connection
- [x] Test Alembic connection
- [x] Create temporary migration database
- [x] Generate initial database migration
- [x] Test initial migration
- [x] Compare original and temporary database schemas
- [x] Back up original database
- [x] Establish migration baseline
- [x] Verify migration revision
- [x] Verify database schema synchronization



### Phase 5: Document Processing

**Status: In Progress**

#### Document Upload and Validation

- [x] Install document processing packages
- [x] Create document upload API
- [x] Configure local file storage
- [x] Implement file extension validation
- [x] Implement file size validation
- [x] Implement empty file validation
- [x] Implement UUID-based filenames
- [x] Test successful document upload
- [ ] Complete remaining file validation tests

#### PostgreSQL Metadata Integration

- [x] Configure SQLAlchemy database sessions
- [x] Create temporary test user
- [x] Integrate document upload with PostgreSQL
- [x] Implement user existence validation
- [x] Implement database rollback and file cleanup
- [x] Verify successful document metadata storage
- [x] Verify rejected upload creates no database record

#### Text Extraction

- [x] Create text extraction service
- [x] Implement PDF text extraction
- [x] Implement TXT text extraction
- [x] Implement Markdown text extraction
- [x] Implement HTML text extraction
- [x] Preserve PDF page numbers
- [x] Test all four extraction methods
- [x] Integrate text extraction with FastAPI
- [x] Implement document path validation
- [x] Implement extraction error handling
- [x] Implement document status update
- [x] Verify extracted status in PostgreSQL
- [ ] Verify empty text extraction handling
- [ ] Complete remaining extraction API tests

#### Text Preprocessing and Normalization

- [x] Create text_preprocessor.py
- [x] Implement Unicode normalization
- [x] Implement control character removal
- [x] Implement whitespace normalization
- [x] Implement line break normalization
- [x] Preserve paragraph boundaries
- [x] Preserve PDF page metadata
- [x] Test sample text preprocessing
- [x] Test uploaded document preprocessing
- [x] Verify page number preservation
- [x] Integrate preprocessing with FastAPI
- [x] Implement preprocessing status update
- [x] Verify preprocessed status in PostgreSQL
- [ ] Complete dedicated Unicode and control character tests

#### Document Chunking

- [x] Create chunking_service.py
- [x] Implement fixed-size chunking
- [x] Implement configurable chunk size
- [x] Implement configurable chunk overlap
- [x] Implement chunk indexing
- [x] Implement page number preservation
- [x] Test fixed-size chunking
- [x] Integrate fixed-size chunking with FastAPI
- [x] Implement chunking configuration validation
- [x] Implement document chunking status update
- [x] Verify chunked status in PostgreSQL
- [x] Implement structure-aware chunking
- [x] Implement paragraph-based splitting
- [x] Implement sentence-based splitting
- [x] Test structure-aware chunking
- [x] Integrate structure-aware chunking with FastAPI
- [x] Install Sentence Transformers
- [x] Create embedding_service.py
- [x] Configure all-MiniLM-L6-v2 model
- [x] Download pretrained embedding model
- [x] Verify 384-dimensional embeddings
- [x] Implement semantic chunking
- [x] Implement cosine similarity
- [x] Implement configurable similarity threshold
- [x] Test semantic grouping
- [x] Test page number preservation
- [x] Test maximum chunk size
- [x] Implement all three chunking strategy options
- [x] Integrate semantic chunking with FastAPI
- [x] Verify all three chunking API strategies
- [ ] Complete remaining API validation tests
- [ ] Verify all chunk metadata

#### Duplicate Detection

- [x] Create deduplication_service.py
- [x] Implement SHA-256 content hashing
- [x] Implement exact duplicate detection
- [x] Implement near-duplicate detection
- [x] Implement cosine similarity comparison
- [x] Implement configurable duplicate threshold
- [x] Implement redundant chunk removal
- [x] Implement chunk reindexing
- [x] Preserve original source metadata
- [x] Implement empty input handling
- [x] Integrate deduplication with FastAPI
- [x] Implement deduplication mode selection
- [x] Implement document status update
- [x] Verify deduplicated status in PostgreSQL
- [ ] Complete remaining duplicate detection tests
- [ ] Verify all API response counts
- [ ] Store duplicate source metadata permanently


#### Document Chunk Storage

- [x] Inspect existing DocumentChunk model
- [x] Add JSONB source metadata columns
- [x] Generate Alembic migration
- [x] Apply database migration
- [x] Verify JSONB columns in PostgreSQL
- [x] Create chunk_storage_service.py
- [x] Implement permanent chunk storage
- [x] Implement strategy-based chunk replacement
- [x] Implement content hash storage
- [x] Implement source metadata storage
- [x] Implement near-duplicate metadata storage
- [x] Integrate chunk storage with FastAPI
- [x] Implement document status update
- [x] Verify fixed-size chunk storage
- [x] Verify structure-aware chunk storage
- [x] Verify semantic chunk storage
- [x] Verify duplicate database record prevention
- [x] Verify total stored chunk count
- [x] Verify stored document status
- [ ] Confirm repeated processing replacement count
- [ ] Verify non-empty near-duplicate metadata

#### Complete Document Processing Pipeline

- [ ] Integrate extraction and preprocessing
      with chunking and duplicate detection
- [ ] Create complete document processing API
- [ ] Implement processing error handling
- [ ] Verify document processing status transitions
- [ ] Test complete document processing workflow
- [ ] Update project documentation
- [ ] Commit and push completed Phase 5 to GitHub

### Phase 6: Embeddings and Vector Search

**Status: Pending**

- [ ] Configure Sentence Transformers
- [ ] Select embedding model
- [ ] Generate document chunk embeddings
- [ ] Configure ChromaDB
- [ ] Create vector collections
- [ ] Store embeddings in ChromaDB
- [ ] Link embeddings with PostgreSQL chunks
- [ ] Generate query embeddings
- [ ] Implement dense vector search
- [ ] Implement similarity scoring
- [ ] Implement top-k vector retrieval
- [ ] Implement vector deletion
- [ ] Test vector search functionality

### Phase 7: Hybrid Search and Reranking

**Status: Pending**

- [ ] Configure BM25 keyword search
- [ ] Create BM25 document index
- [ ] Implement keyword retrieval
- [ ] Integrate dense vector retrieval
- [ ] Implement Reciprocal Rank Fusion
- [ ] Combine dense and keyword results
- [ ] Configure Cross-Encoder model
- [ ] Implement result reranking
- [ ] Implement configurable top-k retrieval
- [ ] Implement retrieval strategy selection
- [ ] Implement chunking strategy selection
- [ ] Create hybrid search API
- [ ] Compare dense-only and hybrid retrieval
- [ ] Test hybrid search performance

### Phase 8: RAG Answer Generation

**Status: Pending**

- [ ] Select and configure LLM
- [ ] Configure LangChain
- [ ] Create prompt templates
- [ ] Implement context construction
- [ ] Integrate retrieved document chunks
- [ ] Implement answer generation
- [ ] Generate inline citations
- [ ] Implement citation source mapping
- [ ] Implement LLM-based citation verification
- [ ] Implement composite confidence scoring
- [ ] Configure low-confidence threshold
- [ ] Implement answer abstention
- [ ] Store user questions
- [ ] Store generated answers
- [ ] Store citation verification results
- [ ] Implement query history API
- [ ] Create RAG question-answering API
- [ ] Test complete RAG pipeline

### Phase 9: React Frontend Development

**Status: Pending**

- [ ] Initialize React application
- [ ] Configure frontend project structure
- [ ] Design responsive user interface
- [ ] Create registration page
- [ ] Create login page
- [ ] Implement backend authentication
- [ ] Implement authorization and document access control
- [ ] Create user dashboard
- [ ] Create document upload interface
- [ ] Create document management interface
- [ ] Display document processing status
- [ ] Create question-answering interface
- [ ] Display generated answers
- [ ] Display source citations
- [ ] Display citation verification status
- [ ] Display confidence scores
- [ ] Create search configuration interface
- [ ] Create query history interface
- [ ] Create evaluation dashboard
- [ ] Integrate React with FastAPI
- [ ] Implement loading and error handling
- [ ] Test desktop and mobile responsiveness

### Phase 10: Evaluation, Testing and Deployment

**Status: Pending**

- [ ] Configure RAGAS
- [ ] Create golden question-answer dataset
- [ ] Implement answer correctness evaluation
- [ ] Implement faithfulness evaluation
- [ ] Implement retrieval relevance evaluation
- [ ] Implement citation accuracy evaluation
- [ ] Calculate overall evaluation scores
- [ ] Store evaluation results in PostgreSQL
- [ ] Compare chunking strategies
- [ ] Compare retrieval strategies
- [ ] Compare retrieval with and without reranking
- [ ] Measure response time
- [ ] Perform backend testing
- [ ] Perform frontend testing
- [ ] Perform integration testing
- [ ] Perform security testing
- [ ] Configure Docker
- [ ] Configure Docker Compose
- [ ] Prepare production environment
- [ ] Deploy application
- [ ] Complete project documentation
- [ ] Prepare project demonstration
- [ ] Prepare final project report

---

## Database Status

| Table | Status |
|---|---|
| users | Created |
| documents | Created |
| document_chunks | Created |
| queries | Created |
| answers | Created |
| citations | Created |
| evaluation_results | Created |

**Database Tables:** 7 out of 7 created.

**Foreign Key Relationships:** 7 out of 7 verified.

**Database Migrations:** Initial migration baseline established.

---

## Verified Database Relationships

| Parent Table | Child Table | Foreign Key |
|---|---|---|
| users | documents | user_id |
| documents | document_chunks | document_id |
| users | queries | user_id |
| queries | answers | query_id |
| answers | citations | answer_id |
| document_chunks | citations | chunk_id |
| answers | evaluation_results | answer_id |

---

## Current Status

**Completed:**

- Initial project setup
- Python virtual environment configuration
- Git and GitHub configuration
- FastAPI backend setup
- Swagger API documentation
- PostgreSQL database integration
- SQLAlchemy configuration
- Database initialization script
- All seven database models
- All seven PostgreSQL tables
- Verification of all seven foreign key relationships
- Database constraint verification
- Alembic migration configuration
- Initial database migration baseline
- Document upload API
- File validation implementation
- Local document storage
- PostgreSQL document metadata integration
- Multi-format text extraction
- PDF page number preservation
- Text extraction API integration
- Text preprocessing and normalization
- Unicode normalization implementation
- Control character removal implementation
- Whitespace and line break normalization
- Paragraph and page metadata preservation
- FastAPI preprocessing integration
- PostgreSQL preprocessing status verification

**Current Phase:** Phase 5 - Document Processing.

**Latest Milestone:** Permanent PostgreSQL chunk
storage with all three chunking strategies.

**Next Task:** Final document processing validation
and ChromaDB integration.

**Last Updated:** December 23, 2026.
**GitHub Status:** Latest preprocessing changes
must be committed and pushed if not already completed.
**GitHub Status:** Latest database model changes must be committed and pushed if not already completed.

---

## Project Repository

https://github.com/akhilas094/RAG-Hybrid-Search

---

## Last Updated

December 18, 2026
