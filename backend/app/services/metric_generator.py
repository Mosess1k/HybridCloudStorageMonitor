import random

def generate_storage_metric():
    return {
        "read_iops": random.uniform(1000, 5000),
        "write_iops": random.uniform(800, 4000),
        "latency_ms": random.uniform(1, 20),
        "capacity_used_percent": random.uniform(40, 95),
        "replication_lag_seconds": random.uniform(0, 15)
    }
