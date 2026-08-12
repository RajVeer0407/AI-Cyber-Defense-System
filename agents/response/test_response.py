from agents.response.response_agent import ResponseAgent


# Decision Agent ka sample output
decision = {
    "risk_score": 100,
    "severity": "CRITICAL",
    "recommended_action": "ISOLATE_SOURCE"
}


# Start Response Agent in safe dry-run mode
agent = ResponseAgent(dry_run=True)

# Process the decision
response = agent.respond(decision)

print("\nResponse:")
print(response)
