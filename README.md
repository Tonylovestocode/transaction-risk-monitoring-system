# Transaction Risk Monitoring System

## Overview
This project simulates real-time transaction risk evaluation used in financial institutions. It ingests transactions via a REST API, applies explainable rule-based risk checks, computes a numerical risk score, assigns a decision (APPROVE / REVIEW / FLAG), and writes each decision to an audit log for traceability.

The focus is on:
- **Explainability** (transparent rules vs black-box decisions)
- **Low-latency evaluation** (fast scoring for real-time workflows)
- **Auditability** (every decision is recorded for review/compliance)

## Features
- **Transaction ingestion API** (`POST /transactions`)
- **Rule-based risk engine** (e.g., high amount, transaction velocity spike)
- **Risk scoring + decision bands**
  - 0–39: APPROVE
  - 40–69: REVIEW
  - 70–100: FLAG
- **Audit logging** to `audit.log` (JSON lines)
- **Interactive API documentation** via Swagger UI (`/docs`)

## Tech Stack
- **Python**, **FastAPI**
- **Pydantic** (request/response validation)
- **Velocity tracking**
  - Local MVP: in-memory sliding window
  - Production-ready design: Redis-compatible state store

## API

### POST `/transactions`
Evaluates a transaction and returns a risk decision.

**Request body**
```json
{
  "transaction_id": "txn-001",
  "user_id": "user-123",
  "amount": 6200,
  "merchant": "Apple",
  "country": "US",
  "timestamp": "2025-01-01T12:00:00"
}
Response

json
Copy code
{
  "transaction_id": "txn-001",
  "risk_score": 50,
  "decision": "REVIEW",
  "triggered_rules": ["HIGH_AMOUNT"]
}
Running Locally
1) Create and activate a virtual environment (PowerShell)
powershell
Copy code
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
2) Start the server
powershell
Copy code
uvicorn app.main:app --reload
3) Open Swagger UI
http://127.0.0.1:8000/docs

Demo Scenarios (Quick Interview Demos)
A) High amount triggers
Send a single transaction with amount >= 5000.
Expected:

triggered_rules includes HIGH_AMOUNT

decision typically REVIEW

B) Velocity spike triggers
Send 6+ transactions quickly with the same user_id.
Expected:

triggered_rules includes VELOCITY_SPIKE

C) Escalation to FLAG
Send rapid transactions (velocity spike) and a high amount transaction.
Expected:

triggered_rules includes HIGH_AMOUNT + VELOCITY_SPIKE

score >= 70 → FLAG

Audit Logging
Each evaluated transaction is appended to audit.log as a JSON line containing:

transaction_id

risk_score

decision

triggered rules

timestamp

This provides an audit trail for traceability and review.

Project Structure
graphql
Copy code
app/
  main.py        # API entrypoint
  models.py      # Request/response schemas
  rules.py       # Risk rules (explainable checks)
  scoring.py     # Score calculation and decision bands
  audit.py       # Audit log writer
requirements.txt
README.md


