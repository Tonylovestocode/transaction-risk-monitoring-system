from fastapi import FastAPI
from app.models import Transaction, RiskResponse
from app.rules import run_rules
from app.scoring import calculate_score, decision_from_score
from app.audit import log_audit


app = FastAPI(title="Transaction Risk Monitoring System")

@app.post("/transactions", response_model=RiskResponse)
def process_transaction(txn: Transaction):
    triggered_rules = run_rules(txn)
    risk_score = calculate_score(triggered_rules)
    decision = decision_from_score(risk_score)

    log_audit(txn.transaction_id, risk_score, decision, triggered_rules)

    return RiskResponse(
        transaction_id=txn.transaction_id,
        risk_score=risk_score,
        decision=decision,
        triggered_rules=triggered_rules
    )





