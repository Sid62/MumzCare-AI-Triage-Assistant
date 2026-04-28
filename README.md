# Mumz AI Customer Support Triage Assistant

AI-powered multilingual customer support triage system.

## Features

- Intent classification
- Urgency detection
- Sentiment analysis
- Suggested action
- Suggested reply
- Escalation decision
- Confidence scoring

Supports:
- English
- Arabic

## Tech Stack

Backend:
:contentReference[oaicite:0]{index=0}

Frontend:
:contentReference[oaicite:1]{index=1}

LLM:
:contentReference[oaicite:2]{index=2}

Database:
:contentReference[oaicite:3]{index=3}

## Setup

```bash
git clone <repo_link>
cd mumz_ai_triage
pip install -r requirements.txt
```

Create `.env`

```text
MISTRAL_API_KEY=your_key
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

## Architecture

User Input  
↓  
LLM Analysis  
↓  
Validation  
↓  
Confidence Check  
↓  
Escalation Decision  
↓  
Response

## Demo Video

Add Loom link here.

## AI Usage

- ChatGPT for architecture brainstorming
- Cursor for refactoring
- Mistral API for classification

## Limitations

- Limited eval dataset
- LLM output variability
- Requires internet connection