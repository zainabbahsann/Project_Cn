from fastapi import FastAPI

app = FastAPI(title="CN Project API")

@app.get("/")
def home():
    return {"message": "CN Project backend is running"}


@app.get("/api/v1/health")
def health_check():
    return {"status": "healthy"}