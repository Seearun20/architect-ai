from fastapi import FastAPI

app = FastAPI(
    title="CodeBlueprint API",
    version="0.1.0",
    description="AI Software Architecture Analysis Platform"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to CodeBlueprint"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }