# Incident 001: Elevated API Latency

## Summary
On 2025-11-18, API latency breached the defined SLO for p95 response time.

## Impact
- 7% of users experienced slow responses
- No complete outage

## Root Cause
Increased request volume combined with inefficient downstream calls.

## Detection
Error budget burn alert triggered via Prometheus.

## Resolution
- Reduced downstream timeout
- Added caching layer

## Learnings
- Latency SLOs detected user pain earlier than CPU alerts
- Error-budget-based alerting reduced noise

## Action Items
- Load test before releases
- Improve trace sampling