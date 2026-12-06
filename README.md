# Sample FastAPI for Kubernetes

A small stateless application for practicing deployment to an Ubuntu VM.
No database or Flyway integration is needed for this first demo.

## Endpoints

| Path | Purpose |
| --- | --- |
| `/` | Greeting and container hostname |
| `/health` | Kubernetes liveness check |
| `/ready` | Kubernetes readiness check |
| `/docs` | Interactive API documentation |

## Run locally on Ubuntu

From this project's directory, with Python 3.12 and venv support installed:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Open http://localhost:8000/docs on the same machine.
For Windows PowerShell, create the environment with `python -m venv .venv`
and use `.\.venv\Scripts\Activate.ps1` to activate it.

## Build and try the container

With Docker installed and running:

```bash
docker build -t sample-fastapi:v1 .
docker run --rm -p 8000:8000 sample-fastapi:v1
```

## Push to Docker Hub

Replace YOUR_DOCKERHUB_USERNAME with your actual username in these commands
and in `k8s/deployment.yaml`. Use a public repository for this simple demo;
private repositories require Kubernetes image pull credentials.
Build on the Ubuntu VM, or use a build platform matching its CPU architecture.

```bash
docker login
docker tag sample-fastapi:v1 YOUR_DOCKERHUB_USERNAME/sample-fastapi:v1
docker push YOUR_DOCKERHUB_USERNAME/sample-fastapi:v1
```

## Deploy to an existing Kubernetes cluster

These steps assume Kubernetes is already installed on the VM and kubectl is
configured for that cluster. For K3s, you can use `sudo k3s kubectl` in place
of `kubectl` if that is how your VM provides cluster access.

```bash
kubectl apply -f k8s/
kubectl rollout status deployment/sample-fastapi --timeout=120s
kubectl get pods,services
kubectl logs deployment/sample-fastapi
```

Open `http://YOUR_VM_IP:30080/docs`. The VM must be reachable from your browser,
and its firewall/cloud security rules must allow TCP 30080 from your client.
A local NAT-based VM may need port forwarding or bridged networking.
This demo uses HTTP; add an Ingress and TLS for a public deployment.

Alternatively, on a machine with configured cluster access:

```bash
kubectl port-forward service/sample-fastapi 8080:80
```

Then open http://localhost:8080/docs on that machine.

## Deploy a new version

Build and push your updated image with tag `v2`, then run:

```bash
kubectl set image deployment/sample-fastapi api=YOUR_DOCKERHUB_USERNAME/sample-fastapi:v2
kubectl rollout status deployment/sample-fastapi --timeout=120s
```

Also update the image tag in `k8s/deployment.yaml` so later applies keep v2.

## Remove the demo from Kubernetes

```bash
kubectl delete -f k8s/
```

Dependencies use bounded version ranges for this learning sample. Lock exact
tested versions and pin the base image digest before adopting it for production.
