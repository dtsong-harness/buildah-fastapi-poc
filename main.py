from fastapi import FastAPI

app = FastAPI(title="Buildah POC", version="1.0.0")


@app.get("/")
def root():
    return {"message": "Hello from Buildah on GKE Autopilot"}


@app.get("/health")
def health():
    return {"status": "ok"}
