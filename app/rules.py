
from datetime import datetime, timedelta
HIGH_AMOUNT_THRESHOLD = 5000
VELOCITY_LIMIT = 5  # txns
WINDOW_SECONDS = 60

def check_high_amount(txn):
    if txn.amount >= HIGH_AMOUNT_THRESHOLD:
        return "HIGH_AMOUNT"
    return None

from datetime import datetime

VELOCITY_LIMIT = 5  # txns
WINDOW_SECONDS = 60

# In-memory store: user_id -> list of timestamps
_user_tx_times: dict[str, list[float]] = {}

def check_velocity(txn):
    now = datetime.utcnow().timestamp()

    times = _user_tx_times.get(txn.user_id, [])
    # Keep only timestamps within the last WINDOW_SECONDS
    times = [t for t in times if t >= now - WINDOW_SECONDS]
    times.append(now)

    _user_tx_times[txn.user_id] = times

    if len(times) > VELOCITY_LIMIT:
        return "VELOCITY_SPIKE"
    return None

    key = f"user:{txn.user_id}:txns"
    now = datetime.utcnow().timestamp()

    redis_client.zadd(key, {txn.transaction_id: now})
    redis_client.zremrangebyscore(key, 0, now - WINDOW_SECONDS)

    count = redis_client.zcard(key)
    if count > VELOCITY_LIMIT:
        return "VELOCITY_SPIKE"
    return None

def run_rules(txn):
    triggered = []

    for rule in [check_high_amount, check_velocity]:
        result = rule(txn)
        if result:
            triggered.append(result)

    return triggered
