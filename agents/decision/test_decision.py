from agents.decision.decision_agent import DecisionAgent


# Dummy correlated incident
incident = {
    "events": [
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
    ],
    "event_count": 3,
    "threat_types": ["DDoS", "PortScan"]
}


# Start Decision Agent
agent = DecisionAgent()

# Make decision
decision = agent.decide(incident)

print("\nDecision:")
print(decision)
