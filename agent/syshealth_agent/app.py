from flask import Flask, Response, request, jsonify
from prometheus_client import Gauge, generate_latest, CONTENT_TYPE_LATEST
import psutil
import os
import time

HOST_ID = os.getenv("HOST_ID", "unknown")
DISK_PATH = os.getenv("DISK_PATH", "/")  # you can change later if you mount a /data volume

app = Flask(__name__)

cpu_pct = Gauge("syshealth_cpu_percent", "CPU usage percent", ["host"])
mem_pct = Gauge("syshealth_mem_percent", "Memory usage percent", ["host"])
disk_pct = Gauge("syshealth_disk_percent", "Disk usage percent", ["host"])


def _get_cpu_percent():
    # short interval makes it responsive without blocking too long
    return float(psutil.cpu_percent(interval=0.2))

def _get_mem_percent():
    return float(psutil.virtual_memory().percent)

def _get_disk_percent():
    return float(psutil.disk_usage(DISK_PATH).percent)


@app.get("/metrics")
def metrics():
    cpu_value = _get_cpu_percent()
    mem_value = _get_mem_percent()
    disk_value = _get_disk_percent()

    cpu_pct.labels(host=HOST_ID).set(cpu_value)
    mem_pct.labels(host=HOST_ID).set(mem_value)
    disk_pct.labels(host=HOST_ID).set(disk_value)

    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


@app.get("/health")
def health():
    return {"ok": True, "host": HOST_ID}


# --------------------------
# Load test endpoints (local demo only)
# --------------------------

@app.post("/test/cpu")
def test_cpu():
    seconds = int(request.args.get("seconds", "15"))
    end = time.time() + max(1, seconds)

    x = 0.0
    while time.time() < end:
        # busy work
        x = (x + 3.14159) * 1.000001
        if x > 1e9:
            x = 0.0

    return jsonify({"ok": True, "type": "cpu", "seconds": seconds})


@app.post("/test/memory")
def test_memory():
    mb = int(request.args.get("mb", "300"))
    seconds = int(request.args.get("seconds", "20"))

    mb = max(10, mb)
    seconds = max(1, seconds)

    # allocate mb megabytes and keep it for duration
    blob = bytearray(mb * 1024 * 1024)
    # touch the memory so it’s actually committed
    for i in range(0, len(blob), 4096):
        blob[i] = 1

    time.sleep(seconds)

    return jsonify({"ok": True, "type": "memory", "mb": mb, "seconds": seconds})


@app.post("/test/disk")
def test_disk():
    mb = int(request.args.get("mb", "500"))
    seconds = int(request.args.get("seconds", "10"))

    mb = max(10, mb)
    seconds = max(1, seconds)

    path = os.path.join("/tmp", f"syshealth_disk_spike_{HOST_ID}.bin")

    # write mb megabytes
    chunk = b"\0" * (1024 * 1024)
    with open(path, "wb") as f:
        for _ in range(mb):
            f.write(chunk)
        f.flush()
        os.fsync(f.fileno())

    time.sleep(seconds)

    # cleanup
    try:
        os.remove(path)
    except OSError:
        pass

    return jsonify({"ok": True, "type": "disk", "mb": mb, "seconds": seconds, "path": path})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
