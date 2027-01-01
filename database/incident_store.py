import sqlite3
import json

from pathlib import Path
from datetime import datetime, timezone
from contextlib import closing


class IncidentStore:

    def __init__(self, db_path=None):

        self.db_path = (
            Path(db_path)
            if db_path is not None
            else Path(__file__).parent / "incidents.db"
        )

        self.db_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.initialize_database()

        print("Incident Database initialized!")

    def initialize_database(self):

        with closing(sqlite3.connect(self.db_path)) as conn:

            with conn:

                conn.execute("""
                    CREATE TABLE IF NOT EXISTS incidents (
                        incident_id TEXT PRIMARY KEY,
                        source_ip TEXT,
                        first_seen TEXT,
                        last_seen TEXT,
                        event_count INTEGER,
                        threat_types TEXT,
                        risk_score INTEGER,
                        severity TEXT,
                        recommended_action TEXT,
                        response_status TEXT,
                        created_at TEXT
                    )
                """)

    def save_incident(self, result):

        incident = result["incident"]
        decision = result["decision"]
        response = result["response"]

        with closing(sqlite3.connect(self.db_path)) as conn:

            with conn:

                conn.execute("""
                    INSERT INTO incidents (
                        incident_id,
                        source_ip,
                        first_seen,
                        last_seen,
                        event_count,
                        threat_types,
                        risk_score,
                        severity,
                        recommended_action,
                        response_status,
                        created_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    incident["incident_id"],
                    incident["source_ip"],
                    incident["first_seen"],
                    incident["last_seen"],
                    incident["event_count"],
                    json.dumps(incident["threat_types"]),
                    decision["risk_score"],
                    decision["severity"],
                    decision["recommended_action"],
                    response["status"],
                    datetime.now(timezone.utc).isoformat()
                ))

        print("Incident saved:", incident["incident_id"])

    def get_incidents(self):

        with closing(sqlite3.connect(self.db_path)) as conn:

            conn.row_factory = sqlite3.Row

            rows = conn.execute("""
                SELECT * FROM incidents
                ORDER BY created_at DESC
            """).fetchall()

            incidents = []

            for row in rows:

                incident = dict(row)

                incident["threat_types"] = json.loads(
                    incident["threat_types"]
                )

                incidents.append(incident)

            return incidents