# Topic 8 — Customer Support Agent in Code

A grounded customer-support agent with a 28-article knowledge base, local TF-IDF retrieval, SQLite ticket actions, refund safeguards, PII redaction, deterministic escalation, a 50-case evaluator, and a small live web interface.

## Quick start
```powershell
python -m pip install -r requirements.txt
python -m pytest -v
python retrieval_questions.py
python eval_support.py
python run_demo.py
```

## Project bundle
The complete assessment source, KB, sample ticket store, 50 labelled evaluation cases, automated tests, execution traces, logs, CSV/JSON results, architecture notes, and PDF report are included in `Topic8_Customer_Support_Agent_Complete.zip`. Extract it to inspect the full project tree.

## Evaluation
Verified locally against Python 3.11: 13 automated tests passed; 50 labelled conversations scored 100% correctness, 94% containment, zero harmful actions, and 100% escalation agreement; retrieval Recall@3 was 1.00 on 10 labelled questions. Metrics are from the included synthetic assessment set, not a production guarantee.

## Safety
Refunds are capped at USD 100, require explicit human approval, and are idempotent. Ticket text is untrusted. Email, phone, and card-like identifiers are redacted before audit logging. Legal/chargeback language, prompt injection, low retrieval confidence, three failed attempts, suspected compromise, and above-cap refund requests are escalated.

## Deployment note
The web interface is a demonstration surface around the local support workflow. The included SQLite store is ephemeral on Render unless replaced with a managed persistent database. Do not use sample credentials or sample tickets as real customer data. No API keys are required.

## Reflection and limitations
Retrieval is deliberately local and deterministic (TF-IDF/cosine), rather than hosted embeddings, so it runs offline without secrets. A semantic embedding backend, persistent managed database, authenticated staff roles, robust human-queue integration, and broader human-labelled evaluation are future production improvements.