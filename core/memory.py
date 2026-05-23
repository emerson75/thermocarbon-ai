import json
from typing import List
from core.models import CognitiveMemoryRecord

class CognitiveMemory:
    def __init__(self) -> None:
        self.records: List[CognitiveMemoryRecord] = []

    def store(self, record: CognitiveMemoryRecord) -> None:
        self.records.append(record)

    def export_json(self) -> str:
        return json.dumps(
            [
                {
                    "record_id": record.record_id,
                    "timestamp": record.timestamp.isoformat(),
                    "feedstock_names": record.feedstock_names,
                    "product_type": record.product_type.value,
                    "formulation": record.formulation,
                    "sensor_snapshot": record.sensor_snapshot,
                    "control_command": record.control_command,
                    "observed_quality_score": record.observed_quality_score,
                }
                for record in self.records
            ],
            ensure_ascii=False,
            indent=2,
        )
