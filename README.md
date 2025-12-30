# otel-slo-sre-demo
Demonstrate SLO-driven reliability using OpenTelemetry in a cloud-native environment with integrated with Github Actions CI and AI Incident Summarizer 
```
┌──────────┐
│  Users   │
└────┬─────┘
     │
     ▼
┌──────────────┐
│ CloudFront   │
│  + WAF       │
└────┬─────────┘
     │
     ▼
┌──────────────┐
│ LoadBalancer │
└────┬─────────┘
     │
     ▼
┌──────────────────────────┐
│ OTel-Instrumented App    │
│  (Flask API)             │
│                          │
│ - Traces                 │
│ - Metrics                │
│ - Logs                   │
└────┬─────────────────────┘
     │ OTLP
     ▼
┌──────────────────────────┐
│ OpenTelemetry Collector  │
│                          │
│ - Sampling               │
│ - Enrichment             │
│ - Batching               │
└────┬─────────────────────┘
     │
     ▼
┌──────────────────────────┐
│ Prometheus               │
│                          │
│ - SLIs                   │
│ - SLOs                   │
│ - Error Budget Burn      │
└────┬─────────────────────┘
     │
     ▼
┌──────────────────────────┐
│ Alertmanager             │
└────┬─────────────────────┘
     │
     ▼
┌──────────────────────────┐
│ AI Incident Summarizer   │
│                          │
│ - Incident Summary       │
│ - Impact Analysis        │
│ - Suggested Actions      │
└────┬─────────────────────┘
     │
     ▼
┌──────────────────────────┐
│ Blameless Postmortems    │
│  (Markdown Reports)      │
└──────────────────────────┘
```