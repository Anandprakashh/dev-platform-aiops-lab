-------------------------------------dev-platform-aiops---------------------------------------

Prereqs: Minikube, Argo CD, Prometheus/Grafana.

Steps:

    kubectl create ns dev-platform-aiops

    kubectl apply -n dev-platform-aiops -f platform/

    Port‑forward and hit the app
