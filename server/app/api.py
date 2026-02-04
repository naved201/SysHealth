import os
from datetime import datetime
from flask import Flask, request, jsonify
import psycopg2
from psycopg2.extras import Json

app = Flask(__name__)

def get_db_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "postgres"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=os.getenv("DB_NAME", "syshealth"),
        user=os.getenv("DB_USER", "syshealth"),
        password=os.getenv("DB_PASSWORD", "syshealth_pw"),
    )

def parse_ts(x):
    if not x:
        return None
    # handle trailing Z
    return datetime.fromisoformat(x.replace("Z", "+00:00"))

@app.get("/health")
def health():
    return jsonify({"ok": True})

@app.post("/alerts/webhook/grafana")
def grafana_webhook():
    payload = request.get_json(force=True) or {}
    top_status = payload.get("status")  # firing/resolved sometimes at top level
    alerts = payload.get("alerts", []) or []

    inserted = 0

    with get_db_conn() as conn:
        with conn.cursor() as cur:
            for a in alerts:
                labels = a.get("labels", {}) or {}
                annotations = a.get("annotations", {}) or {}

                alert_name = labels.get("alertname") or a.get("title") or "unknown_alert"
                alert_state = a.get("status") or top_status or "unknown"

                severity = labels.get("severity")
                metric = labels.get("metric")
                host = labels.get("host") or labels.get("hostname")
                instance = labels.get("instance")
                job = labels.get("job")

                starts_at = parse_ts(a.get("startsAt"))
                ends_at = parse_ts(a.get("endsAt"))

                summary = annotations.get("summary")
                message = annotations.get("description") or annotations.get("message")

                cur.execute(
                    """
                    INSERT INTO events
                      (alert_name, alert_state, severity, metric, host, instance, job,
                       starts_at, ends_at, summary, message, raw_payload)
                    VALUES
                      (%s, %s, %s, %s, %s, %s, %s,
                       %s, %s, %s, %s, %s)
                    """,
                    (
                        alert_name,
                        alert_state,
                        severity,
                        metric,
                        host,
                        instance,
                        job,
                        starts_at,
                        ends_at,
                        summary,
                        message,
                        Json(payload),
                    ),
                )
                inserted += 1

    return jsonify({"ok": True, "inserted": inserted})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
