from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import StorageMetric
from ..schemas import StorageMetricResponse
from ..services.metric_generator import generate_storage_metric
from ..services.anomaly_detection import detect_anomalies
from ..services.prediction import predict_capacity_growth

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/generate")
def create_metric(db: Session = Depends(get_db)):
    data = generate_storage_metric()
    metric = StorageMetric(**data)
    db.add(metric)
    db.commit()
    db.refresh(metric)
    return metric

@router.get("/", response_model=list[StorageMetricResponse])
def get_metrics(db: Session = Depends(get_db)):
    return db.query(StorageMetric).all()

@router.get("/anomalies")
def get_anomalies(db: Session = Depends(get_db)):
    metrics = db.query(StorageMetric).all()

    data = [
        [
            m.read_iops,
            m.write_iops,
            m.latency_ms,
            m.capacity_used_percent,
            m.replication_lag_seconds
        ]
        for m in metrics
    ]

    return {"anomalies": detect_anomalies(data)}

@router.get("/predict-capacity")
def predict_capacity(db: Session = Depends(get_db)):
    metrics = db.query(StorageMetric).all()
    capacity_data = [m.capacity_used_percent for m in metrics]
    prediction = predict_capacity_growth(capacity_data)

    return {"future_capacity_estimate": prediction}
