from agents.collector.collector_agent import CollectorAgent


# Dummy raw security event
raw_event = {
    "source_ip": "192.168.1.10",
    "destination_ip": "192.168.1.20",
    "protocol": "TCP",
    "event_type": "network_flow"
}


# Start Collector Agent
agent = CollectorAgent()

# Collect the raw event
collected_event = agent.collect(raw_event)

print("\nCollected Event:")
print(collected_event)
