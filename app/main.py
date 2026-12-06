import os

from fastapi import FastAPI

app = FastAPI(title="Sample FastAPI", version="1.0.0")


@app.get("/")
def home():
    return {"message": "Hello from FastAPI!", "hostname": os.getenv("HOSTNAME", "local")}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/ready")
def ready():
    # No external dependencies yet; the app is ready once it can serve requests.
    return {"status": "ready"}

