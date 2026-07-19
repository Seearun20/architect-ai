from fastapi import FastAPI

app = FastAPI(
    title="CodeBlueprint API",
    version="0.1.0",
    description="AI Software Architecture Analysis Platform"
)


from app.api.repositories import router as repository_router

app.include_router(repository_router)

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