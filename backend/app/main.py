from fastapi import FastAPI
from .database import engine
from .models import Base
from .routes import metrics, health

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Hybrid Cloud Storage Performance Monitor",
    description="Enterprise-aligned hybrid cloud storage monitoring system"
)

app.include_router(metrics.router, prefix="/metrics", tags=["Metrics"])
app.include_router(health.router, prefix="/health", tags=["Health"])
