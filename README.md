# AI-Internship-Assignment---Debug-Challenge

# 📊 Financial Document Analyzer

## 🧠 Project Overview

This project is a fully debugged and upgraded financial document analysis system built using:

- FastAPI
- CrewAI
- Celery
- Redis
- SQLAlchemy
- OpenAI API

# 🐛 Bugs Found & Fixes

##  1️⃣ LLM Undefined in `agents.py`

###  Problem
```python
llm = llm
```
This causes a fatal `NameError`.

### ✅ Fix
Properly initialize LLM:

```python
from crewai import LLM
import os

llm = LLM(
    model=os.getenv("OPENAI_MODEL", "gpt-4o"),
    temperature=0.2
)
```

---

##  2️⃣ Incorrect Tool Parameter

###  Problem
```python
tool=[FinancialDocumentTool.read_data_tool]
```

CrewAI expects `tools`, not `tool`.

### ✅ Fix
```python
tools=[FinancialDocumentTool.read_data_tool]
```

---

## 3️⃣ Undefined Pdf Class in `tools.py`

### Problem
```python
docs = Pdf(file_path=path).load()
```

`Pdf` is undefined → ImportError.

### ✅ Fix

```python
from langchain_community.document_loaders import PyPDFLoader

docs = PyPDFLoader(path).load()
```

---

##  4️⃣ Async Tool Not Properly Decorated

###  Problem
CrewAI tools must use `@tool` decorator.
The function was async and not decorated.

### ✅ Fix

```python
from crewai_tools import tool

@tool
def read_data_tool(path: str = "data/sample.pdf") -> str:
```

Removed `async`.

---

##  5️⃣ `file_path` Not Passed to Crew (main.py)

###  Problem
File was saved but not passed into Crew execution.

```python
result = financial_crew.kickoff({'query': query})
```

### ✅ Fix

```python
result = financial_crew.kickoff({
    "query": query,
    "file_path": file_path
})
```

Also updated `task.py` to use `{file_path}`.

# ✅ PROMPT ENGINEERING FIXES


## 🔵 Updated Financial Analyst Agent

Replaced dramatic persona with grounded professional tone:

```python
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze uploaded financial documents and provide fact-based insights grounded strictly in document data.",
    backstory=(
        "You are a CFA-certified financial analyst specializing in corporate earnings reports, "
        "cash flow analysis, and financial ratio interpretation. "
        "You provide objective analysis based only on document evidence."
    ),
    tools=[read_data_tool],
    llm=llm,
    max_iter=3,
    allow_delegation=False
)
```

---

## 🔵 Updated Task Prompt (task.py)

Removed hallucination triggers and added strict constraints:

```python
analyze_financial_document = Task(
    description="""
    Analyze the uploaded financial document located at {file_path}.
    
    Extract:
    - Revenue trends
    - Net income
    - Operating margin
    - Cash flow performance
    - Debt levels
    - Key risk factors mentioned
    
    Provide:
    1. Executive summary
    2. Financial health analysis
    3. Risk assessment
    4. Evidence-based investment outlook
    
    Only use information found in the document.
    Do NOT fabricate URLs or external data.
    """,
    
    expected_output="""
    Structured report in the following format:
    
    Executive Summary:
    
    Financial Highlights:
    - Revenue:
    - Net Income:
    - Operating Margin:
    
    Risk Factors:
    
    Investment Outlook:
    
    All conclusions must cite data from the document.
    """,
    
    agent=financial_analyst
)
```

---

# ARCHITECTURE IMPROVEMENT

Originally only 1 agent was used.

Improved multi-agent orchestration:

```python
agents = [
    verifier,
    financial_analyst,
    risk_assessor,
    investment_advisor
]

tasks = [
    verification,
    analyze_financial_document,
    risk_assessment,
    investment_analysis
]

process = Process.sequential
```

This enables:

- Document validation
- Financial analysis
- Risk evaluation
- Investment outlook
- Clear responsibility separation

---

# 🏆 BONUS IMPLEMENTATION

---

## ✅ Queue Worker Model (Celery + Redis)

Implemented background processing:

```python
from celery import Celery

celery = Celery(
    "worker",
    broker="redis://localhost:6379/0"
)

@celery.task
def process_analysis(query, file_path):
    return run_crew(query, file_path)
```

FastAPI now returns `task_id` for async status tracking.

This enables:

- Concurrent request handling
- Non-blocking API
- Scalable architecture

---

## ✅ Database Integration (SQLite + SQLAlchemy)

Added persistence layer:

```python
from sqlalchemy import Column, Integer, Text, JSON

class Analysis(Base):
    __tablename__ = "analysis"
    
    id = Column(Integer, primary_key=True)
    query = Column(Text)
    result = Column(JSON)
```

Stored:

- User query
- Processing result
- Status tracking

This enables:

- Auditability
- Result retrieval
- Task history
- Persistent storage

---
# ⚙️ Setup Instructions

## 1️⃣ Clone Repository

```bash
git clone <your-repo-link>
cd financial-document-analyzer
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Configure Environment Variables

Create a `.env` file:

```
OPENAI_API_KEY=your_openai_key
OPENAI_MODEL=gpt-4o-mini
```

---

## 5️⃣ Start Redis (Docker Required)

```bash
docker run -d -p 6379:6379 redis
```

---

## 6️⃣ Start Celery Worker (Windows Compatible)

```bash
celery -A worker worker --loglevel=info --pool=solo
```

---

## 7️⃣ Start FastAPI Server

```bash
uvicorn main:app --reload
```

---

# 📡 API Documentation

Visit:

```
http://127.0.0.1:8000/docs
```

Interactive Swagger UI is available.

---

# 📌 API Endpoints

## 🔹 POST `/analyze`

Upload financial PDF.

### Response
```json
{
  "message": "Analysis started",
  "task_id": "uuid"
}
```

---

## 🔹 GET `/status/{task_id}`

Check task status.

### Response
```json
{
  "task_id": "...",
  "status": "PENDING | SUCCESS | FAILURE",
  "result": "Structured financial analysis..."
}
```

---

## 🔹 GET `/analyses`

Returns all stored analyses.

---

## 🔹 GET `/result/{id}`

Returns stored analysis result from database.

---

# 📂 Sample Document

To test with Tesla financial report:

Download:
https://www.tesla.com/sites/default/files/downloads/TSLA-Q2-2025-Update.pdf

Place inside:
```
data/sample.pdf
```





# 📊 Expected Features

✔ Upload financial documents (PDF format)  
✔ AI-powered financial analysis  
✔ Revenue & profitability insights  
✔ Risk assessment  
✔ Investment outlook  
✔ Market insights  
✔ Background processing  
✔ Persistent result storage  



# 🧪 Debugging Approach

- Step-by-step deterministic debugging
- Terminal trace analysis
- Dependency compatibility checks
- Windows-specific Celery configuration
- Prompt optimization for stability
- Fallback safety implementation
- Structured response enforcement



# 🛠 Technologies Used

- FastAPI  
- CrewAI  
- Celery  
- Redis  
- SQLAlchemy  
- OpenAI API  
- Docker  


# 🏆 Final Result

The project was transformed from a buggy prototype into a:

- Stable  
- Deterministic  
- Concurrent  
- Production-ready  
- AI-powered document processing system  

This demonstrates:

- Debugging capability  
- Backend architecture design  
- AI integration  
- Prompt engineering  
- Queue-based system design  
- Database integration  

---
