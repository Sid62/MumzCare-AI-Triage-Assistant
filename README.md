# Mumz AI Customer Support Triage Assistant

AI-powered multilingual customer support triage system for analyzing customer support messages and generating structured triage outputs.


## Demo Video

A walkthrough of the project, architecture, live demo, and evaluation results:

🔗 https://www.loom.com/share/7de0142132014e83b53dbb3f1b6e732d


## Features

- Intent classification  
- Urgency detection  
- Sentiment analysis  
- Suggested action generation  
- Suggested reply generation  
- Escalation decision  
- Confidence scoring  

### Supported Languages

- English  
- Arabic  

---

## Tech Stack

### Backend
- FastAPI

### Frontend
- Streamlit

### LLM
- Mistral API

### Database
- SQLite

---

## Setup Instructions

Clone repository:

```bash
git clone <repo_link>
cd mumz_ai_triage
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create `.env` file:

```text
MISTRAL_API_KEY=your_key_here
```

Run backend:

```bash
python -m uvicorn app.main:app --reload
```

Run frontend:

```bash
streamlit run frontend/app.py
```

Run evaluator:

```bash
python -m app.evaluator
```

---

## Architecture

```text
User Input
   ↓
Frontend (Streamlit)
   ↓
Backend API (FastAPI)
   ↓
Mistral API
   ↓
Structured JSON Validation
   ↓
Confidence Scoring
   ↓
Escalation Decision
   ↓
Response
```

---


---

## Evaluation

Evaluation test cases are included in:

```text
tests/test_cases.json
```

Detailed evaluation results are available in:

```text
EVALS.md
```

---

## Tradeoffs

Project design decisions and tradeoffs are documented in:

```text
TRADEOFFS.md
```

---

## AI Usage

Tools used during development:

- ChatGPT for architecture planning and debugging
- Cursor for code refactoring
- Mistral API for triage classification and response generation

---

## Limitations

- Limited evaluation dataset
- LLM output variability
- Requires internet connection
- Confidence score depends on model output

---

## Future Improvements

- Human-in-the-loop feedback system
- Better confidence calibration
- Analytics dashboard
- CRM integration
- Ticket routing automation
