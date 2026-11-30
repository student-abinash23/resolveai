# ResolveAI – Intelligent IT Service Desk & Knowledge Assistant

ResolveAI is an AI-powered IT service desk system that combines Machine Learning classification, Retrieval-Augmented Generation (RAG) with Google Gemini and ChromaDB, a robust FastAPI backend with MySQL/SQLite persistence, and an interactive Streamlit operations & analytics dashboard.

---

## 🚀 Key Features

1. **ML Ticket Triage**: Automatically predicts IT ticket **Category** (`Network & VPN`, `Hardware`, `Software & Access`, `Email & Collaboration`, `Security`) and **Priority** (`Low`, `Medium`, `High`, `Critical`) with confidence scores.
2. **Context-Grounded Knowledge Assistant (RAG)**: LangChain + ChromaDB vector search retrieves official IT Standard Operating Procedures (SOPs) and generates step-by-step troubleshooting solutions using **Google Gemini**.
3. **Enterprise REST API**: Built on **FastAPI**, featuring real-time triage endpoints, ticket lifecycle management, status updates, and operational analytics.
4. **Flexible Database Persistence**: Seamless support for **MySQL** (via `pymysql` and SQLAlchemy) with immediate out-of-the-box fallback to SQLite.
5. **Interactive Operations & Analytics Dashboard**: Built with **Streamlit**, **Pandas**, and **Plotly** for real-time KPI metrics, category breakdowns, priority distributions, and ticket resolution workflows.

---

## 🛠️ Project Structure

```text
resolveai/
├── app/
│   ├── main.py                  # FastAPI server entrypoint
│   ├── config.py                # Pydantic environment & app settings
│   ├── database.py              # SQLAlchemy engine & session factory
│   ├── models.py                # Ticket & Knowledge base ORM tables
│   ├── schemas.py               # Pydantic request/response schemas
│   ├── seed.py                  # Historical ticket generator for analytics
│   ├── ml/
│   │   ├── dataset.py           # Curated IT service desk dataset
│   │   ├── train.py             # TF-IDF + LogisticRegression pipelines
│   │   └── predictor.py         # Category & Priority inference engine
│   ├── rag/
│   │   ├── knowledge_base/      # IT SOP markdown documents (VPN, MFA, Hardware, etc.)
│   │   ├── ingest.py            # ChromaDB vector store ingestion
│   │   └── chain.py             # LangChain + Gemini RAG pipeline
│   └── routers/
│       ├── tickets.py           # Ticket creation, triage, listing & updates
│       ├── assistant.py         # Knowledge assistant Q&A & re-indexing
│       └── analytics.py         # Service desk operational metrics
├── ui/
│   └── streamlit_app.py         # Multi-view Streamlit UI & Plotly dashboard
├── tests/                       # Test suite (pytest)
├── .env.example                 # Example environment variables
├── requirements.txt             # Project dependencies
└── README.md
```

---

## ⚡ Quick Start

### 1. Train the ML Models & Seed Data
```bash
cd C:\Users\LENOVO\.gemini\antigravity\scratch\resolveai
python -m app.ml.train
python -m app.rag.ingest
python -m app.seed
```

### 2. Launch the FastAPI Backend
```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```
Swagger API docs available at: `http://127.0.0.1:8000/docs`

### 3. Launch the Streamlit Dashboard
```bash
python -m streamlit run ui/streamlit_app.py
```
Open your browser at: `http://localhost:8501`

---

## 🗄️ MySQL Configuration
To connect to a live MySQL server:
1. Ensure your MySQL server is running (e.g., via XAMPP or MySQL Server).
2. Set `DATABASE_URL` in your `.env`:
   ```env
   DATABASE_URL=mysql+pymysql://root:yourpassword@localhost:3306/resolveai
   ```
3. ResolveAI will automatically connect, create the required tables, and execute all queries against MySQL.
