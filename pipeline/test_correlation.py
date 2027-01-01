import pandas as pd
import numpy as np
import json

from tempfile import TemporaryDirectory
from pipeline.main import CyberDefensePipeline

df = pd.read_csv(
    "data/raw/MachineLearningCVE/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"
)

df = df.replace([np.inf, -np.inf], np.nan)
df = df.dropna().drop_duplicates()

attacks = df[df[" Label"] == "DDoS"].head(5)
samples = attacks.drop(columns=[" Label"]).to_dict(
    orient="records"
)

sources = [
    ("192.0.2.10", "10:00:00"),
    ("192.0.2.10", "10:00:20"),
    ("192.0.2.10", "10:00:40"),
    ("192.0.2.20", "10:00:45"),
    ("192.0.2.10", "10:02:00")
]

events = []

for features, (ip, time) in zip(samples, sources):

    events.append({
        "features": features,
        "metadata": {
            "source_ip": ip,
            "destination_ip": "198.51.100.100",
            "timestamp": f"2026-12-31T{time}+00:00"
        }
    })

with TemporaryDirectory() as temp_dir:

    pipeline = CyberDefensePipeline(
        db_path=f"{temp_dir}/test_incidents.db"
    )

    result = pipeline.process_batch(events)

    assert len(pipeline.store.get_incidents()) == 3

print(json.dumps(result, indent=4))

# Verify correlation
assert result["total_threats"] == 5
assert len(result["results"]) == 3

counts = sorted(
    item["incident"]["event_count"]
    for item in result["results"]
)

assert counts == [1, 1, 3]

print("\nCORRELATION TEST PASSED!")
