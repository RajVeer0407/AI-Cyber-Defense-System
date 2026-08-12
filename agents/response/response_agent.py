class ResponseAgent:

    def __init__(self, dry_run=True):
        self.dry_run = dry_run
        print("Response Agent initialized!")

    def respond(self, decision):
        """
        Execute or simulate the recommended response.
        """

        action = decision.get("recommended_action")
        severity = decision.get("severity")
        risk_score = decision.get("risk_score")

        response = {
            "action": action,
            "severity": severity,
            "risk_score": risk_score,
            "status": "SIMULATED"
        }

        if self.dry_run:
            print(f"DRY RUN: Would execute action -> {action}")
            return response

        # Actual response actions will be implemented later.
        response["status"] = "EXECUTED"

        return response
