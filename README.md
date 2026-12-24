# Topic 8 — Customer Support Agent in Code

A grounded customer-support agent with a 28-article knowledge base, offline TF-IDF retrieval, SQLite ticket actions, refund safeguards, PII redaction, deterministic escalation, a 50-case evaluator, and a live Flask interface.

## Live demo
https://customer-support-agent-topic8.onrender.com

## Quick start
```powershell
python -m pip install -r requirements.txt
python unpack_bundle.py
cd Topic8_Customer_Support_Agent
python -m pip install -r requirements.txt
python -m pytest -v
python retrieval_questions.py
python eval_support.py
python run_demo.py
```

## Source bundle layout
The complete assessment project is stored in the repository as a compressed XZ archive encoded across the text files in `bundle_parts/`. Run `python unpack_bundle.py` to reconstruct the normal `Topic8_Customer_Support_Agent/` source tree. The unpacker also applies the current sentiment-policy overlay from `patches/`. The GitHub Actions and Render build both run the unpacker before testing/serving the app.

## Verified results
- **15 automated tests passed** (including sentiment escalation and message-level above-cap refund regression tests).
- **50 labelled conversations:** 100% correctness, 94% containment, zero harmful actions, 100% escalation agreement, USD 0.0000 external API spend per ticket.
- **Retrieval Recall@3:** 1.00 across 10 labelled questions.
- Three adversarial transcripts and four structured JSON traces are included.
- Render build completed successfully and the service health check returned HTTP 200.

These results are from the synthetic assessment dataset, not a production guarantee. The agreement metric is the assessment starter's per-case escalation match calculation, not a mathematically strict precision-only denominator.

## Safety
Refunds are capped at USD 100, require explicit human approval, and are idempotent. The normal agent loop never issues a refund. The public web demo does **not** expose a refund approval endpoint; financial actions must use a trusted internal staff workflow. Ticket text is untrusted. Email, phone, and card-like identifiers are redacted before audit logging. Escalation covers legal/chargeback language, low sentiment, suspected account compromise, prompt injection, three failed attempts, low retrieval confidence, and above-cap refund requests.

## Implementation and limitations
Retrieval deliberately uses local TF-IDF/cosine scoring rather than hosted embeddings, so it works without API keys and has no external model/API spend. The sentiment check is a deterministic lexicon heuristic, not a trained classifier. The Render free web service uses a local SQLite file which may reset on instance replacement/redeploy, so this is a demonstration, not a production customer-data store. Production hardening would require authenticated staff roles, durable managed storage, real human queue integration, a trained sentiment model, and broader human-labelled evaluation.

## Reflection and supporting files
The extracted project README contains the 300-word reflection. See its `REPORT.md`, `ARCHITECTURE.md`, `outputs/`, `traces/`, and `audit.log` for written explanation and execution evidence. The required Loom/YouTube demonstration must still be recorded and submitted separately.
