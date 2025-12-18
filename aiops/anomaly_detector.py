from sklearn.ensemble import IsolationForest
import numpy as np

ERROR_THRESHOLD = 30  # rule-based threshold

def count_errors(logs: str) -> int:
    patterns = ("ERROR:", "Exception on /", "RuntimeError: AI GitOps injected failure")
    return sum(1 for line in logs.splitlines() if any(p in line for p in patterns))

def detect_anomaly(error_count: int) -> dict:
    baseline = [0, 1, 2, 0, 1, 3, 0]
    data = np.array(baseline + [error_count]).reshape(-1, 1)
    model = IsolationForest(contamination=0.1, random_state=42)
    model.fit(data[:-1])
    pred = model.predict(data)[-1]
    ml_alert = (pred == -1)
    rule_alert = (error_count >= ERROR_THRESHOLD)
    return {
        "error_count": error_count,
        "rule_alert": rule_alert,
        "ml_alert": ml_alert,
    }
