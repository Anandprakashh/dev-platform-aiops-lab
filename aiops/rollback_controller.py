import subprocess
import sys

ARGO_APP = "flask-app"

def run_cmd(cmd, check=True, capture_output=True, text=True):
    print(f"$ {cmd}")
    result = subprocess.run(cmd, shell=True, check=False,
                            capture_output=capture_output, text=text)
    if check and result.returncode != 0:
        print(f"Command failed (rc={result.returncode}): {result.stderr.strip()}")
        sys.exit(result.returncode)
    return result.stdout

def rollback_with_argocd():
    cmd = f"argocd app rollback {ARGO_APP} 1"
    run_cmd(cmd, check=False)
    print("✅ Triggered Argo CD rollback command.")
