import pandas as pd
import numpy as np

from tempfile import TemporaryDirectory
from pipeline.main import CyberDefensePipeline


df = pd.read_csv(
    "data/raw/MachineLearningCVE/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"
)

df = df.replace([np.inf, -np.inf], np.nan)
df = df.dropna().drop_duplicates()


with TemporaryDirectory() as temp_dir:

    pipeline = CyberDefensePipeline(
        db_path=f"{temp_dir}/test_incidents.db"
    )

    for label in ["BENIGN", "DDoS"]:

        sample = df[df[" Label"] == label].iloc[0]

        event = sample.drop(" Label").to_dict()

        result = pipeline.process(event)

        print("\nActual Label:", label)
        print("Pipeline Output:", result)

        assert result["detection"]["label"] == label

        if label == "BENIGN":
            assert len(result["results"]) == 0
        else:
            assert len(result["results"]) == 1

    assert len(pipeline.store.get_incidents()) == 1

    print("\nSINGLE EVENT TEST PASSED!")
