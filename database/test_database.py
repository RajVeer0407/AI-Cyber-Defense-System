import json

from database.incident_store import IncidentStore

store = IncidentStore()

incidents = store.get_incidents()

print("\nTotal Saved Incidents:", len(incidents))

print("\nIncident History:")

print(json.dumps(incidents, indent=4))
