## Improved README text you can paste

```markdown
# dev-platform-aiops-lab

A small internal developer platform on Kubernetes with GitOps-style deployments and an AIOps self‑healing controller that analyses application logs and can trigger automated rollback.

## Overview

This lab demonstrates:

- A sample Flask application packaged as a reusable **app template**.
- A **platform layer** that deploys the app into its own namespace with Kubernetes manifests and Argo CD tracking.
- An **AIOps controller** that fetches pod logs, detects anomalies (rule‑based + Isolation Forest), and can call Argo CD rollback.

## Prerequisites

- Minikube (or any Kubernetes cluster)
- Argo CD installed in the `argocd` namespace
- Prometheus + Grafana stack (e.g. kube‑prometheus‑stack)

## Quickstart

1. Create namespace for this lab:

   ```
   kubectl create namespace dev-platform-aiops
   ```

2. Deploy the platform components (Deployment + Service + Argo CD ServiceMonitors):

   ```
   kubectl apply -n dev-platform-aiops -f platform/
   ```

3. Check the app:

   ```
   kubectl get deploy,svc,pods -n dev-platform-aiops
   kubectl port-forward svc/flask-service -n dev-platform-aiops 8080:80
   ```

   Open http://localhost:8080 to see the Flask app.

## Structure

- `app-template/` – Flask example service (`app.py`, `Dockerfile`, tests)
- `platform/` – Kubernetes manifests for Deployment, Service, and Argo CD ServiceMonitors
- `aiops/` – Log‑based anomaly detector and rollback controller (Isolation Forest + Argo CD CLI)

Future additions: CI/CD pipeline example and a CronJob to run the AIOps controller automatically.
```
