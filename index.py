from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import numpy as np

app = FastAPI()

# Enable CORS for POST requests from any origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST"],
    allow_headers=["*"],
)

# Preloaded telemetry data from q-latency-vercel.json
telemetry_data = [
  {"region": "apac", "service": "support", "latency_ms": 161.37, "uptime_pct": 98.404, "timestamp": 20250301},
  {"region": "apac", "service": "checkout", "latency_ms": 127.65, "uptime_pct": 97.503, "timestamp": 20250302},
  {"region": "apac", "service": "recommendations", "latency_ms": 211.04, "uptime_pct": 98.511, "timestamp": 20250303},
  {"region": "apac", "service": "checkout", "latency_ms": 195.89, "uptime_pct": 97.568, "timestamp": 20250304},
  {"region": "apac", "service": "checkout", "latency_ms": 140.77, "uptime_pct": 99.402, "timestamp": 20250305},
  {"region": "apac", "service": "checkout", "latency_ms": 118.78, "uptime_pct": 98.907, "timestamp": 20250306},
  {"region": "apac", "service": "payments", "latency_ms": 135.42, "uptime_pct": 97.721, "timestamp": 20250307},
  {"region": "apac", "service": "support", "latency_ms": 123.87, "uptime_pct": 97.246, "timestamp": 20250308},
  {"region": "apac", "service": "catalog", "latency_ms": 139.45, "uptime_pct": 99.107, "timestamp": 20250309},
  {"region": "apac", "service": "payments", "latency_ms": 169.44, "uptime_pct": 97.518, "timestamp": 20250310},
  {"region": "apac", "service": "recommendations", "latency_ms": 172.95, "uptime_pct": 98.074, "timestamp": 20250311},
  {"region": "apac", "service": "analytics", "latency_ms": 118.33, "uptime_pct": 97.382, "timestamp": 20250312},
  {"region": "emea", "service": "analytics", "latency_ms": 142.62, "uptime_pct": 97.242, "timestamp": 20250301},
  {"region": "emea", "service": "support", "latency_ms": 148.82, "uptime_pct": 98.292, "timestamp": 20250302},
  {"region": "emea", "service": "recommendations", "latency_ms": 154.53, "uptime_pct": 98.45, "timestamp": 20250303},
  {"region": "emea", "service": "payments", "latency_ms": 142.72, "uptime_pct": 98.909, "timestamp": 20250304},
  {"region": "emea", "service": "support", "latency_ms": 129.06, "uptime_pct": 98.594, "timestamp": 20250305},
  {"region": "emea", "service": "recommendations", "latency_ms": 206.49, "uptime_pct": 97.845, "timestamp": 20250306},
  {"region": "emea", "service": "support", "latency_ms": 162.41, "uptime_pct": 98.032, "timestamp": 20250307},
  {"region": "emea", "service": "recommendations", "latency_ms": 129.82, "uptime_pct": 97.224, "timestamp": 20250308},
  {"region": "emea", "service": "recommendations", "latency_ms": 126.48, "uptime_pct": 97.435, "timestamp": 20250309},
  {"region": "emea", "service": "recommendations", "latency_ms": 211.13, "uptime_pct": 99.249, "timestamp": 20250310},
  {"region": "emea", "service": "catalog", "latency_ms": 147.15, "uptime_pct": 97.701, "timestamp": 20250311},
  {"region": "emea", "service": "recommendations", "latency_ms": 141.27, "uptime_pct": 98.516, "timestamp": 20250312},
  {"region": "amer", "service": "catalog", "latency_ms": 232.57, "uptime_pct": 97.284, "timestamp": 20250301},
  {"region": "amer", "service": "recommendations", "latency_ms": 200.3, "uptime_pct": 99.49, "timestamp": 20250302},
  {"region": "amer", "service": "payments", "latency_ms": 162.74, "uptime_pct": 99.409, "timestamp": 20250303},
  {"region": "amer", "service": "support", "latency_ms": 194.05, "uptime_pct": 98.117, "timestamp": 20250304},
  {"region": "amer", "service": "analytics", "latency_ms": 146.23, "uptime_pct": 97.921, "timestamp": 20250305},
  {"region": "amer", "service": "analytics", "latency_ms": 154.51, "uptime_pct": 97.508, "timestamp": 20250306},
  {"region": "amer", "service": "checkout", "latency_ms": 105.59, "uptime_pct": 97.178, "timestamp": 20250307},
  {"region": "amer", "service": "support", "latency_ms": 185.42, "uptime_pct": 97.408, "timestamp": 20250308},
  {"region": "amer", "service": "checkout", "latency_ms": 138.2, "uptime_pct": 98.815, "timestamp": 20250309},
  {"region": "amer", "service": "checkout", "latency_ms": 173.95, "uptime_pct": 98.838, "timestamp": 20250310},
  {"region": "amer", "service": "checkout", "latency_ms": 217.91, "uptime_pct": 99.004, "timestamp": 20250311},
  {"region": "amer", "service": "recommendations", "latency_ms": 219.48, "uptime_pct": 99.369, "timestamp": 20250312}
]

@app.post("/")
async def check_latency(request: Request):
    body = await request.json()
    regions = body.get("regions", [])
    threshold = body.get("threshold_ms")

    # Filter data by requested regions
    filtered = [entry for entry in telemetry_data if entry["region"] in regions]

    result = {}

    for region in regions:
        region_data = [d for d in filtered if d["region"] == region]

        latencies = np.array([d["latency_ms"] for d in region_data])
        uptimes = np.array([d["uptime_pct"] for d in region_data]) / 100.0  # convert to fraction

        breaches = np.sum(latencies > threshold) if latencies.size > 0 else 0

        if latencies.size > 0:
            avg_latency = float(np.mean(latencies))
            p95_latency = float(np.percentile(latencies, 95))
            avg_uptime = float(np.mean(uptimes))
        else:
            avg_latency = None
            p95_latency = None
            avg_uptime = None

        result[region] = {
            "avg_latency": avg_latency,
            "p95_latency": p95_latency,
            "avg_uptime": avg_uptime,
            "breaches": int(breaches),
        }
    return result
