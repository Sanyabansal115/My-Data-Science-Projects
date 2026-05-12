from fastapi import FastAPI
from app.routers.predict import router as predict_router

app = FastAPI(
    title="Financial Anomaly Detection API",
    version="1.0.0"
)

app.include_router(predict_router)

@app.get("/")
def read_root():
    return {"message": "Financial Anomaly Detection API"}

@app.get("/health")
def health():
    return {"status": "ok"}
