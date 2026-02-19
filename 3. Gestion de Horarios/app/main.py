from fastapi import FastAPI
from config.settings import settings
# We will import routes later once created
# from app.api.routes import api_router

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

@app.get("/")
def root():
    return {"message": f"Welcome to {settings.PROJECT_NAME} running on {settings.ENVIRONMENT} environment."}

@app.get("/health")
def health_check():
    return {"status": "ok"}
