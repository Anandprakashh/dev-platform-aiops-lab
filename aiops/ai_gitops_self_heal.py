from datetime import datetime

from rollback_controller import run_cmd, rollback_with_argocd
from anomaly_detector import count_errors, detect_anomaly

NAMESPACE = "dev-platform-aiops"
DEPLOYMENT = "flask-app"

def get_flask_logs(lines=500):
    cmd = f"kubectl logs deployment/{DEPLOYMENT} -n {NAMESPACE} --tail={lines}"
    return run_cmd(cmd)

def main():
    print(f"[{datetime.utcnow().isoformat()}] Fetching Flask logs via kubectl...")
    logs = get_flask_logs(500)
    error_count = count_errors(logs)
    print(f"Current ERROR count in last 500 lines: {error_count}")

    if error_count == 0:
        print("ℹ️ No ERROR logs found, nothing to do.")
        return

    result = detect_anomaly(error_count)
    print(f"Rule-based spike? {result['rule_alert']}")
    print(f"IsolationForest anomaly? {result['ml_alert']}")

    if result["rule_alert"] or result["ml_alert"]:
        print("🚨 Anomaly detected in Flask ERROR logs!")
        rollback_with_argocd()
    else:
        print("✅ No significant anomaly detected; no rollback triggered.")

if __name__ == "__main__":
    main()
