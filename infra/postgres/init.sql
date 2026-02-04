CREATE TABLE IF NOT EXISTS hosts (
  host_id TEXT PRIMARY KEY,
  hostname TEXT,
  first_seen TIMESTAMPTZ,
  last_seen TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS metrics (
  id BIGSERIAL PRIMARY KEY,
  host_id TEXT REFERENCES hosts(host_id),
  ts TIMESTAMPTZ NOT NULL,
  cpu_percent REAL,
  mem_percent REAL,
  mem_used BIGINT,
  disk_percent REAL,
  disk_used BIGINT,
  net_sent BIGINT,
  net_recv BIGINT
);

CREATE INDEX IF NOT EXISTS idx_metrics_ts ON metrics(ts);
CREATE INDEX IF NOT EXISTS idx_metrics_host_ts ON metrics(host_id, ts);

CREATE TABLE IF NOT EXISTS events (
  id BIGSERIAL PRIMARY KEY,

  -- Alert identity
  alert_name TEXT NOT NULL,
  alert_state TEXT NOT NULL,     -- firing / resolved

  -- Context
  severity TEXT,
  metric TEXT,
  host TEXT,
  instance TEXT,
  job TEXT,

  -- Timing
  starts_at TIMESTAMPTZ,
  ends_at TIMESTAMPTZ,
  ts TIMESTAMPTZ NOT NULL DEFAULT now(),

  -- Human-readable info
  summary TEXT,
  message TEXT,

  -- Full Grafana payload (for audit/debug)
  raw_payload JSONB
);

CREATE INDEX IF NOT EXISTS idx_events_ts ON events(ts);
CREATE INDEX IF NOT EXISTS idx_events_state ON events(alert_state);
CREATE INDEX IF NOT EXISTS idx_events_alert_name ON events(alert_name);
CREATE INDEX IF NOT EXISTS idx_events_severity ON events(severity);
