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

benign = df[df[" Label"] == "BENIGN"].head(2)
ddos = df[df[" Label"] == "DDoS"].head(3)

samples = pd.concat([benign, ddos])

features = samples.drop(columns=[" Label"])

events = features.to_dict(orient="records")


with TemporaryDirectory() as temp_dir:

    pipeline = CyberDefensePipeline(
        db_path=f"{temp_dir}/test_incidents.db"
    )

    result = pipeline.process_batch(events)

    print(json.dumps(result, indent=4))

    assert result["total_events"] == 5
    assert result["total_threats"] == 3
    assert result["normal_events"] == 2

    assert len(result["results"]) == 3
    assert len(pipeline.store.get_incidents()) == 3

    print("\nBATCH TEST PASSED!")
