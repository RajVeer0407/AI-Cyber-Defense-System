from agents.correlation.correlation_agent import CorrelationAgent


# Dummy security events
events = [
    {
        "label": "DDoS",
        "status": "THREAT",
        "confidence": 0.99
    },
    {
        "label": "DDoS",
        "status": "THREAT",
        "confidence": 0.97
    },
    {
        "label": "PortScan",
        "status": "THREAT",
        "confidence": 0.95
    }
]


# Start Correlation Agent
agent = CorrelationAgent()

# Correlate events
incidents = agent.correlate(events)

print("\nCorrelated Incidents:")
print(incidents)
