from pydantic import BaseModel
from datetime import datetime

class StorageMetricResponse(BaseModel):
    id: int
    read_iops: float
    write_iops: float
    latency_ms: float
    capacity_used_percent: float
    replication_lag_seconds: float
    timestamp: datetime

    class Config:
        from_attributes = True
