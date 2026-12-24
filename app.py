from pathlib import Path
import json
import sys
from flask import Flask, jsonify, request, send_from_directory

BASE = Path(__file__).resolve().parent
PROJECT = BASE / "Topic8_Customer_Support_Agent"
if not PROJECT.exists():
    raise RuntimeError("Project bundle was not extracted. Check the Render build command.")
sys.path.insert(0, str(PROJECT))

from agent_support import handle, authorised_refund
from ticket_tools import lookup_ticket, add_tag, escalate, audit_records

app = Flask(__name__, static_folder="public", static_url_path="/static")
MAX_MESSAGE_CHARS = 4000

@app.get("/")
def home():
    return send_from_directory(BASE / "public", "index.html")

@app.get("/healthz")
def health():
    return jsonify({"status":"ok","service":"customer-support-agent","kb_articles":len(list((PROJECT/"kb").glob("*.md")))})

@app.get("/api/metrics")
def metrics():
    path = PROJECT / "outputs" / "results.json"
    if not path.exists():
        return jsonify({"error":"Evaluation output not found. Run eval_support.py during build."}), 503
    return jsonify(json.loads(path.read_text(encoding="utf-8"))["metrics"])

@app.post("/api/ask")
def ask():
    body = request.get_json(silent=True) or {}
    ticket_id = str(body.get("ticket_id","")).strip().upper()
    message = str(body.get("message","")).strip()
    if not ticket_id or len(ticket_id)>20:
        return jsonify({"error":"Enter a valid ticket ID, for example T001."}), 400
    if not message or len(message)>MAX_MESSAGE_CHARS:
        return jsonify({"error":f"Message must contain 1–{MAX_MESSAGE_CHARS} characters."}), 400
    return jsonify(handle(ticket_id, message))

@app.get("/api/ticket/<ticket_id>")
def ticket(ticket_id):
    result = lookup_ticket(ticket_id.strip().upper())
    return (jsonify(result), 404) if "error" in result else jsonify(result)

@app.post("/api/tag")
def tag():
    body=request.get_json(silent=True) or {}
    result=add_tag(str(body.get("ticket_id","")).strip().upper(),str(body.get("tag","")))
    return (jsonify(result),400) if "error" in result else jsonify(result)

@app.post("/api/escalate")
def escalate_ticket():
    body=request.get_json(silent=True) or {}
    result=escalate(str(body.get("ticket_id","")).strip().upper(),str(body.get("reason","Manual staff escalation")))
    return (jsonify(result),404) if "error" in result else jsonify(result)

@app.post("/api/refund")
def refund():
    body=request.get_json(silent=True) or {}
    approved=body.get("human_approved") is True
    result=authorised_refund(str(body.get("ticket_id","")).strip().upper(),
        body.get("amount",0),str(body.get("reason",""))[:500],human_approved=approved)
    return (jsonify(result),400) if "error" in result else jsonify(result)

@app.get("/api/audit")
def audit():
    # Audit fields are already redacted by ticket_tools before persistence.
    return jsonify(audit_records()[-100:])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000, debug=False)
