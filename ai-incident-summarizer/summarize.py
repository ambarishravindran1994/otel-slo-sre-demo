def summarize_incident(alert, metrics, traces):
    summary = f"""
Incident Summary:
Alert '{alert}' triggered due to elevated error budget burn.

Impact:
Users experienced increased latency and intermittent failures.

Likely Root Cause:
Recent deployment combined with increased traffic caused downstream saturation.

Mitigation:
Rollback deployment and scale backend pods.

Follow-ups:
Add load tests and tighten SLO alerts.
"""
    return summary