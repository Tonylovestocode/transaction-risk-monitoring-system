import json
from datetime import datetime

def log_audit(txn_id, score, decision, rules):
    log = {
        "transaction_id": txn_id,
        "risk_score": score,
        "decision": decision,
        "rules": rules,
        "timestamp": datetime.utcnow().isoformat()
    }

    with open("audit.log", "a") as f:
        f.write(json.dumps(log) + "\n")
