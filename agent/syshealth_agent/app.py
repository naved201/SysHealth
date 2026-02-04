from flask import Flask, Response
from prometheus_client import Gauge, generate_latest, CONTENT_TYPE_LATEST
import psutil

app = Flask(__name__)

cpu_pct = Gauge("syshealth_cpu_percent", "CPU usage percent")
mem_pct = Gauge("syshealth_mem_percent", "Memory usage percent")
disk_pct = Gauge("syshealth_disk_percent", "Disk usage percent")

@app.get("/metrics")
def metrics():
    cpu_pct.set(psutil.cpu_percent(interval=0.2))
    mem_pct.set(psutil.virtual_memory().percent)
    disk_pct.set(psutil.disk_usage("/").percent)
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

@app.get("/health")
def health():
    return {"ok": True}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
