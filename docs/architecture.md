# Architecture

```text
Collector
   ↓
Kafka: network-events
   ↓
Detection Agents
   ├── Random Forest
   ├── Isolation Forest
   └── Rule Agent
   ↓
Kafka: alerts
   ↓
Correlation + MITRE ATT&CK
   ↓
Decision / Risk Scoring
   ↓
Response / Dry Run
   ↓
Dashboard
```

## Design principle

Agents communicate through stable JSON schemas so team members can work independently.
