from flask import Flask, Response
from prometheus_client import Gauge, generate_latest, CONTENT_TYPE_LATEST
import psutil
from prometheus_client import Gauge
import os

HOST_ID = os.getenv("HOST_ID", "unknown")


app = Flask(__name__)


cpu_pct = Gauge("syshealth_cpu_percent", "CPU usage percent", ["host"])
mem_pct = Gauge("syshealth_mem_percent", "Memory usage percent", ["host"])
disk_pct = Gauge("syshealth_disk_percent", "Disk usage percent", ["host"])


@app.get("/metrics")
def metrics():
    cpu_pct.labels(host=HOST_ID).set(cpu_pct)
    mem_pct.labels(host=HOST_ID).set(mem_pct)
    disk_pct.labels(host=HOST_ID).set(disk_pct)
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

@app.get("/health")
def health():
    return {"ok": True}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
