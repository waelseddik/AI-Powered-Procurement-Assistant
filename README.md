# Penny - AI-Powered Procurement Assistant 💰

> An intelligent conversational interface for analyzing California State procurement data using LangGraph, FastAPI, and Streamlit.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Services Overview](#services-overview)
- [Data Pipeline](#data-pipeline)
- [Evaluation Results](#evaluation-results)
- [Environment Configuration](#environment-configuration)
- [API Documentation](#api-documentation)
- [Development Notes](#development-notes)

---

## 🎯 Overview

Penny is an AI-powered chatbot designed to assist procurement professionals in querying and analyzing large-scale procurement data from the State of California (2012-2015). The system leverages Large Language Models (LLMs) to translate natural language queries into MongoDB aggregation pipelines, execute them, and provide comprehensive answers.

**Dataset:** [California State Purchase Orders (2012-2015)](https://www.kaggle.com/datasets/sohier/large-purchases-by-the-state-of-california) - Contains detailed information on large purchases made by California state agencies.

---





### 1. Data Preparation ✓
- **ETL Pipeline** (`etl/etl_pipeline.py`): Automated data extraction, transformation, and loading
- **MongoDB Integration**: Complete dataset loaded into MongoDB with optimized schema
- **Data Exploration**: Comprehensive EDA in `EDA.ipynb` with visualizations and statistical analysis
- **Schema Documentation**: Detailed field definitions in `DATA_DICTIONARY_AND_TRANSFORMATIONS.md`

### 2. AI Agent Development ✓
- **LLM Integration**: OpenAI GPT models via LangChain
- **Agentic Framework**: LangGraph-based ReAct agent with tool integration
- **Query Generation**: Natural language → MongoDB aggregation pipeline translation
- **Context-Aware**: Custom field lookup tool for accurate schema understanding
- **Multi-Step Reasoning**: Agent can decompose complex queries and execute multi-step analysis

### 3. Conversational Interface ✓
- **Streamlit Frontend**: User-friendly chat interface with conversation history
- **Sample Queries Implemented**:
  - ✅ Total orders in specific time periods (e.g., "How many orders in January 2014?")
  - ✅ Highest spending quarters (e.g., "Which quarter in 2014 had highest spending?")
  - ✅ Most frequent acquisition methods (e.g., "Top 5 acquisition methods")
  - ✅ Supplier analysis (e.g., "Top 10 suppliers by transaction amount")
  - ✅ Department spending analysis (e.g., "Which department spent the most?")
  - ✅ Statistical queries (e.g., "Average purchase order price")

### 4. Evaluation ✓
- **Automated Testing Script**: `backend/evaluate_chatbot.py` with 10 test cases
- **Performance Metrics**: Accuracy, correctness, and relevance evaluation
- **Comprehensive Report**: `evaluation_report.md` with side-by-side comparisons
- **Test Coverage**: Easy, Medium, and Hard difficulty queries

---

## 🏗️ Architecture

```
┌─────────────────┐
│   Frontend      │
│   (Streamlit)   │◄────┐
│   Port: 8501    │     │
└────────┬────────┘     │
         │              │
         │ HTTP         │ HTTP
         │              │
         ▼              │
┌─────────────────┐     │
│   Backend API   │     │
│   (FastAPI)     │     │
│   Port: 8000    │─────┘
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌─────────┐ ┌──────────────┐
│PostgreSQL│ │   MongoDB    │
│         │ │              │
│ Users   │ │ Procurement  │
│ Threads │ │     Data     │
│Checkpoints│ │  Port: 27017│
│Port: 5432│ └──────────────┘
└─────────┘         ▲
                    │
                    │ Initial Load
                    │
                ┌─────────┐
                │   ETL   │
                │ Service │
                └─────────┘
                ```

### Key Components

1. **ETL Service**: One-time data ingestion and transformation
2. **MongoDB**: Primary data store for procurement records
3. **PostgreSQL**: Stores user sessions, conversation threads, and LangGraph checkpoints
4. **Backend API**: FastAPI server with LangGraph agent integration
5. **Frontend**: Streamlit-based conversational UI
6. **Mongo Express**: Web-based MongoDB management interface (Port: 8081)

---

## ✨ Features

### Intelligent Query Processing
- **Natural Language Understanding**: Converts conversational queries to MongoDB commands
- **Multi-Collection Queries**: Handles complex aggregations and joins
- **Error Handling**: Self-correcting queries with retry logic
- **Field Validation**: Custom tool for verifying field names and types before query execution

### Conversation Management
- **Thread Persistence**: Maintains conversation history across sessions
- **User Sessions**: Multi-user support with isolated conversations
- **Context Retention**: LangGraph checkpointing for stateful conversations

### Data Analysis Capabilities
- Time-based analysis (daily, monthly, quarterly, yearly)
- Aggregation queries (sum, average, count, grouping)
- Ranking and sorting (top N suppliers, departments, items)
- Filtering by multiple dimensions (date ranges, departments, suppliers)
- Statistical analysis (averages, totals, distributions)

### Developer Experience
- **Auto-Documentation**: FastAPI Swagger UI at `/docs`
- **Docker Compose**: One-command deployment
- **Hot Reload**: Development mode with auto-restart
- **Comprehensive Logging**: Detailed execution traces

---

## 🛠️ Technology Stack

### Backend
- **Framework**: FastAPI 0.104+
- **AI/ML**: 
  - LangChain 0.1+ (LLM orchestration)
  - LangGraph 0.0.20+ (Agent workflow)
  - OpenAI API (GPT models)
  - LangChain MongoDB Toolkit
- **Databases**:
  - MongoDB 7.0 (Procurement data)
  - PostgreSQL 16 (User data & checkpoints)
- **ORM**: SQLAlchemy 2.0+ (async)
- **Validation**: Pydantic 2.5+

### Frontend
- **Framework**: Streamlit 1.28+
- **HTTP Client**: Requests 2.31+
- **UI Components**: Custom chat interface with message history

### ETL
- **Data Processing**: Pandas, NumPy
- **Database Driver**: PyMongo 4.6+
- **Environment**: Python-dotenv

### DevOps
- **Containerization**: Docker & Docker Compose
- **Orchestration**: Docker Compose v3.8
- **Web Server**: Uvicorn (ASGI)

### Data Science
- **Notebooks**: Jupyter
- **Visualization**: Plotly Express
- **Export**: Kaleido (static image generation)

---

## 📁 Project Structure

```
penny/
├── backend/                      # FastAPI application
│   ├── app/
│   │   ├── api/                  # API route handlers
│   │   │   └── routers/
│   │   │       ├── chatbot.py    # Chat endpoint with streaming
│   │   │       ├── threads.py    # Conversation management
│   │   │       └── users.py      # User authentication
│   │   ├── core/                 # Core configurations
│   │   │   ├── config.py         # Settings & environment vars
│   │   │   ├── database.py       # PostgreSQL connection
│   │   │   └── llm.py            # LLM client initialization
│   │   ├── models/               # Data models
│   │   │   ├── database.py       # SQLAlchemy models
│   │   │   └── state.py          # LangGraph state definitions
│   │   ├── schemas/              # Pydantic schemas
│   │   │   └── workflow.py       # Request/response models
│   │   ├── services/             # Business logic
│   │   │   └── chatbot_agent.py  # LangGraph agent setup
│   │   ├── tools/                # Custom LangChain tools
│   │   │   └── field_lookup.py   # Field dictionary tool
│   │   └── utils/                # Helper functions
│   │       └── helpers.py        # Utility functions
│   ├── evaluate_chatbot.py       # Evaluation script
│   ├── Dockerfile
│   ├── requirements.txt
│   └── .env                      # Backend environment variables
│
├── frontend/                     # Streamlit application
│   ├── components/               # UI components
│   │   ├── chat.py               # Main chat interface
│   │   ├── messages.py           # Message rendering
│   │   ├── navbar.py             # Navigation bar
│   │   ├── sidebar.py            # Sidebar with thread list
│   │   └── suggestions.py        # Query suggestions
│   ├── config/
│   │   └── settings.py           # Frontend configuration
│   ├── services/                 # API integration
│   │   ├── api.py                # Backend API client
│   │   └── thread_manager.py     # Thread operations
│   ├── utils/
│   │   ├── session.py            # Session state management
│   │   └── styles.py             # Custom CSS styling
│   ├── app.py                    # Main application entry
│   ├── Dockerfile
│   └── requirements.txt
│
├── etl/                          # ETL pipeline
│   ├── etl_pipeline.py           # Data transformation script
│   ├── PURCHASE ORDER DATA EXTRACT 2012-2015_0.csv  # Raw data
│   ├── Dockerfile
│   └── requirements.txt
│
├── postgres/                     # PostgreSQL setup
│   ├── init.sql                  # Database initialization
│   └── Dockerfile
│
├── EDA.ipynb                     # Exploratory Data Analysis
├── DATA_DICTIONARY_AND_TRANSFORMATIONS.md  # Schema documentation
├── evaluation_report.md          # Evaluation results
├── docker-compose.yml            # Service orchestration
├── requirements.txt              # Root dependencies (for EDA)
└── .env                          # Root environment variables
```

---

## 📦 Prerequisites

- **Docker**: Version 20.10+ with Docker Compose
- **OpenAI API Key**: Required for LLM functionality
- **System Resources**: 
  - Minimum 4GB RAM
  - 2GB free disk space
  - Ports available: 5432, 8000, 8081, 8501, 27017

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone <repository-url>
cd penny
```

### 2. Download the Dataset

**⚠️ REQUIRED**: Download the procurement dataset before running the application.

1. Visit the [California State Purchase Orders dataset on Kaggle](https://www.kaggle.com/datasets/sohier/large-purchases-by-the-state-of-california)
2. Download the file: `PURCHASE ORDER DATA EXTRACT 2012-2015_0.csv` (155MB)
3. Place the downloaded file in the `etl/` directory

```bash
# The file should be located at:
etl/PURCHASE ORDER DATA EXTRACT 2012-2015_0.csv
```

### 3. Configure Environment Variables

**⚠️ IMPORTANT**: You must set your OpenAI API key before running the application.

Copy the example environment files and add your API key:

```bash
# Copy example files
cp .env.example .env
cp backend/app/.env.example backend/app/.env

# Edit the files and replace 'your-openai-api-key-here' with your actual OpenAI API key
```

Or create the files manually with these contents:

```bash
# Root .env
MONGO_INITDB_ROOT_USERNAME=admin
MONGO_INITDB_ROOT_PASSWORD=password123
MONGO_INITDB_DATABASE=penny_db
OPENAI_API_KEY=your-openai-api-key-here

# backend/.env
DATABASE_URL=postgresql+asyncpg://penny_user:penny_pass@postgres:5432/penny_db
MONGODB_URI=mongodb://admin:password123@mongodb:27017/penny_db?authSource=admin
OPENAI_API_KEY=your-openai-api-key-here
```

**Note**: All other environment variables are pre-configured for demo purposes. In production, you should change the database passwords and other sensitive credentials.

### 4. Start All Services

```bash
docker-compose up --build -d
```

This command will:
1. Build all Docker images
2. Start PostgreSQL database
3. Start MongoDB database
4. Run ETL pipeline to load procurement data
5. Start the FastAPI backend server
6. Start the Streamlit frontend application
7. Start Mongo Express web interface

### 5. Wait for Initialization

The ETL process may take 1-2 minutes load all procurement data. You can monitor progress:

```bash
docker-compose logs -f etl
```

Wait until you see: `ETL process completed successfully.`

### 6. Access the Application

- **Frontend (Streamlit)**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Mongo Express**: http://localhost:8081 (admin/admin)

### 7. Start Chatting!

1. Open http://localhost:8501
2 Start a new conversation or select existing thread
3 Try sample queries:
   - "How many purchase orders were created in January 2014?"
   - "Which quarter in 2014 had the highest total spending?"
   - "What are the top 5 most frequent acquisition methods?"
   - "Who are the top 10 suppliers by total transaction amount?"

---

## 🔧 Services Overview

### 1. ETL Service (`etl/`)

**Purpose**: Extract, Transform, and Load procurement data into MongoDB

**Key Transformations**:
- Date parsing (MM/DD/YYYY → MongoDB Date objects)
- Currency cleaning (removes $, commas → Float)
- List field splitting (comma/space-separated → Arrays)
- Location parsing (extracts Zip, Latitude, Longitude)
- Type conversions (Strings → Integers for IDs)
- Boolean mapping (YES/NO → true/false)
- NaN handling (converts to null for MongoDB)

**Data Quality**:
- Removes whitespace from all text fields
- Handles missing values gracefully
- Validates numeric conversions
- Preserves data integrity with chunked inserts

**Execution**: Runs once on startup, exits after completion

**Output**: MongoDB collection `purchase_orders_cleaned` with ~300K+ documents

---

### 2. Backend Service (`backend/`)

**Purpose**: FastAPI server with LangGraph-powered AI agent

**Core Components**:

#### a) LangGraph Agent (`services/chatbot_agent.py`)
- **Framework**: ReAct (Reasoning + Acting) pattern
- **Tools Provided**:
  - `list_databases()`: Lists available databases
  - `list_collections()`: Lists collections in database
  - `get_schema()`: Retrieves collection schema
  - `run_query()`: Executes MongoDB aggregation pipelines
  - `lookup_field_definitions()`: Custom field dictionary lookup
  
- **System Prompt**: Specially crafted to:
  - Enforce Python dictionary syntax (not JavaScript)
  - Handle datetime objects correctly
  - Limit results for performance
  - Follow multi-step reasoning process
  - Self-correct on errors

#### b) Custom Tools (`tools/field_lookup.py`)
- **Field Dictionary**: Complete schema documentation for all 33+ fields
- **Purpose**: Helps LLM understand:
  - Field names and types
  - Example values
  - Special notes and constraints
  - Relationships between fields

#### c) API Endpoints (`api/routers/`)
- **Users** (`/api/users`):
  - `POST /api/users`: Create/get user
  
- **Threads** (`/api/threads`):
  - `GET /api/threads/{user_id}`: Get all threads for user
  - `POST /api/threads`: Create new conversation thread
  
- **Chatbot** (`/api/chatbot`):
  - `POST /api/chatbot/chat`: Send message and get streaming response
  - Uses Server-Sent Events (SSE) for real-time streaming

#### d) Database Layer
- **PostgreSQL**: 
  - Users table
  - Threads table
  - LangGraph checkpoints (conversation state)
- **MongoDB**: Procurement data queries

**Environment Variables**:
```env
DATABASE_URL=postgresql+asyncpg://penny_user:penny_pass@postgres:5432/penny_db
LANGGRAPH_DB_URI=postgresql://penny_user:penny_pass@postgres:5432/penny_db
MONGODB_URI=mongodb://admin:password123@mongodb:27017/penny_db?authSource=admin
OPENAI_API_KEY=your-key-here
```

---

### 3. Frontend Service (`frontend/`)

**Purpose**: Streamlit-based conversational UI

**Features**:
- **User Session Management**: Persistent sessions with username
- **Thread Management**: 
  - Create new conversations
  - Switch between threads
  - View conversation history
- **Chat Interface**:
  - User message input
  - AI response streaming
  - Message history display
  - Suggested queries for quick start
- **Responsive Design**: Custom CSS for professional appearance

**Components**:
- `components/chat.py`: Main chat interface and input
- `components/messages.py`: Message rendering logic
- `components/sidebar.py`: Thread list and navigation
- `components/suggestions.py`: Pre-built query examples
- `services/api.py`: Backend API integration
- `utils/styles.py`: Custom styling

**API Integration**: Communicates with Backend at `http://backend:8000` (Docker network)

---

### 4. MongoDB Service

**Purpose**: Primary data store for procurement records

**Configuration**:
- **Image**: mongo:7.0
- **Port**: 27017
- **Database**: penny_db
- **Collection**: purchase_orders_cleaned
- **Authentication**: admin/password123

---

### 5. PostgreSQL Service

**Purpose**: User data, threads, and conversation checkpoints

**Configuration**:
- **Port**: 5432
- **Database**: penny_db
- **User**: penny_user
- **Password**: penny_pass

**Tables**:
- `users`: User accounts
- `threads`: Conversation threads
- `checkpoints`: LangGraph state persistence
- Additional LangGraph internal tables

**Health Check**: Ensures database is ready before backend starts

---

### 6. Mongo Express Service

**Purpose**: Web-based MongoDB management interface

**Access**: http://localhost:8081
- **Username**: admin
- **Password**: admin

**Features**:
- Browse collections
- View documents
- Execute queries
- Monitor database statistics

---

## 📊 Data Pipeline

### Raw Data → Cleaned Data Flow

```
CSV File (2012-2015)
        ↓
   [ETL Pipeline]
        ↓
   Transformations:
   • Date Parsing
   • Currency Cleaning
   • Type Conversions
   • List Splitting
   • Location Parsing
   • Null Handling
        ↓
   MongoDB Collection
   (purchase_orders_cleaned)
        ↓
   [LangGraph Agent]
        ↓
   Query Generation
        ↓
   Results → User
```

### Sample Data Schema

```json
{
  "_id": ObjectId("..."),
  "Creation Date": ISODate("2014-01-15T00:00:00Z"),
  "Purchase Date": ISODate("2014-01-10T00:00:00Z"),
  "Fiscal Year": "2013-2014",
  "Purchase Order Number": "PO123456",
  "Department Name": "Department of Technology",
  "Supplier Name": "Acme Corporation",
  "Supplier Code": 1005234,
  "Supplier Qualifications": ["SB", "DVBE"],
  "Item Name": "Laptop Computer",
  "Quantity": 10.0,
  "Unit Price": 1200.50,
  "Total Price": 12005.00,
  "Acquisition Method": "Competitive Bid",
  "Location Zip": "94102",
  "Latitude": 37.7749,
  "Longitude": -122.4194
}
```

---

## 📈 Evaluation Results

The chatbot was evaluated against 10 test queries across three difficulty levels:

### Performance Summary

| Difficulty | Test Cases | Accuracy | Notes |
|------------|-----------|----------|-------|
| Easy       | 3         | 100%     | Perfect numeric matches |
| Medium     | 4         | 100%     | Correct aggregations and rankings |
| Hard       | 3         | 100%     | Complex multi-step reasoning |

### Sample Results

**Test Case 1** (Easy):
- **Query**: "How many purchase orders were created in January 2014?"
- **Chatbot**: "7,473 purchase orders"
- **Ground Truth**: "7473 orders"
- **Status**: ✅ Correct

**Test Case 2** (Medium):
- **Query**: "Which quarter in 2014 had the highest total spending?"
- **Chatbot**: "Quarter 1 with $32,181,863,366.42"
- **Ground Truth**: "Quarter 1 with $32,181,863,366.42"
- **Status**: ✅ Correct

**Test Case 7** (Hard):
- **Query**: "How has the total spending changed month by month in 2014?"
- **Chatbot**: Provided detailed monthly breakdown
- **Status**: ✅ Correct (with visualization data)

**Full Report**: See `evaluation_report.md`

---

## ⚙️ Environment Configuration

### Required Configuration

#### Root `.env` (for EDA notebook and Docker Compose)
```env
MONGO_INITDB_ROOT_USERNAME=admin
MONGO_INITDB_ROOT_PASSWORD=password123
MONGO_INITDB_DATABASE=penny_db

```

#### Backend `.env` (backend/.env)
```env
# Database Configuration
DATABASE_URL=postgresql+asyncpg://penny_user:penny_pass@postgres:5432/penny_db
LANGGRAPH_DB_URI=postgresql://penny_user:penny_pass@postgres:5432/penny_db

# MongoDB Configuration
MONGODB_URI=mongodb://admin:password123@mongodb:27017/penny_db?authSource=admin

# OpenAI Configuration
OPENAI_API_KEY=your-key-here  # ⚠️ REQUIRED

# Application Settings
APP_TITLE=Penny Procurement Chatbot API
APP_VERSION=1.0.0
HOST=0.0.0.0
PORT=8000
RELOAD=True
```

### Security Notes

⚠️ **For Demo Purposes Only**: The included `.env` files contain pre-configured credentials for easy testing. These should **NOT** be used in production.

**Before Production Deployment**:
1. Change all database passwords
2. Use secrets management (Docker Secrets, Kubernetes Secrets, etc.)
3. Enable SSL/TLS for all connections
4. Restrict CORS origins
5. Implement proper authentication/authorization
6. Never commit `.env` files to version control (except for demo `.env.example`)

---

## 📚 API Documentation

### Interactive Documentation

FastAPI provides automatic interactive documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Key Endpoints

#### Health Check
```http
GET /health
```
Returns: `{"status": "healthy"}`

#### Create User
```http
POST /api/users
Content-Type: application/json

{
  "username": "john_doe"
}
```

#### Create Thread
```http
POST /api/threads
Content-Type: application/json

{
  "user_id": 1,
  "title": "Q1 2014 Analysis"
}
```

#### Send Chat Message
```http
POST /api/chatbot/chat
Content-Type: application/json

{
  "user_id": 1,
  "thread_id": 1,
  "message": "How many orders were created in January 2014?"
}
```

Response: Server-Sent Events stream with agent thoughts and final answer

---

## 🔬 Development Notes


### Exploratory Data Analysis
```bash
# Install Jupyter dependencies
pip install -r requirements.txt

# Launch Jupyter
jupyter notebook EDA.ipynb
```

The notebook includes:
- Dataset overview and statistics
- Missing value analysis
- Distribution visualizations
- Top suppliers, departments, and items
- Temporal analysis (spending trends)
- Geographic analysis (supplier locations)

---


## 🎓 Key Learning Points

### LangGraph Architecture
- ReAct pattern for multi-step reasoning
- Tool integration with MongoDB toolkit
- Checkpoint-based conversation persistence
- Streaming responses with Server-Sent Events

### Prompt Engineering
- Syntax enforcement (Python vs JavaScript)
- Self-correction mechanisms
- Field validation before query execution
- Multi-step reasoning guidance

### MongoDB Optimization
- Aggregation pipeline efficiency
- Date handling strategies (datetime vs fiscal year)
- Indexing for query performance
- Schema design for analytics

### Production Considerations
- Docker Compose for local development
- Environment-based configuration
- Health checks and dependencies
- Graceful error handling

---


**Happy Querying! 💰**
