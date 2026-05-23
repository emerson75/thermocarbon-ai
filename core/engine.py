from typing import Dict, List
import uuid
from datetime import datetime
from dataclasses import asdict

from core.models import ProcessTargets, SensorFrame, CognitiveMemoryRecord
from core.database import FeedstockDatabase
from core.interpreter import SensorInterpreter
from core.formulator import FormulationEngine
from core.controller import ProcessController
from core.predictor import QualityPredictor
from core.reporter import TechnicalReportGenerator
from core.memory import CognitiveMemory

class ThermoCarbonAI:
    def __init__(self) -> None:
        self.database = FeedstockDatabase()
        self.interpreter = SensorInterpreter()
        self.formulator = FormulationEngine()
        self.controller = ProcessController()
        self.quality_predictor = QualityPredictor()
        self.memory = CognitiveMemory()
        self.reporter = TechnicalReportGenerator()

    def run_cycle(
        self,
        feedstock_names: List[str],
        targets: ProcessTargets,
        sensor_frame: SensorFrame,
    ) -> Dict[str, object]:
        feedstocks = [self.database.get(name) for name in feedstock_names]
        interpretation = self.interpreter.interpret(sensor_frame)
        formulation = self.formulator.create_formulation(feedstocks, targets)
        command = self.controller.generate_command(formulation, interpretation, targets)
        quality = self.quality_predictor.predict_quality_score(
            formulation, interpretation, targets
        )
        report = self.reporter.generate(
            feedstocks, targets, formulation, interpretation, command, quality
        )

        memory_record = CognitiveMemoryRecord(
            record_id=f"TC-AI-MEM-{uuid.uuid4().hex[:10].upper()}",
            timestamp=datetime.utcnow(),
            feedstock_names=[item.name for item in feedstocks],
            product_type=targets.product_type,
            formulation=formulation.to_dict(),
            sensor_snapshot={
                "timestamp": sensor_frame.timestamp.isoformat(),
                "reactor_temperature_c": sensor_frame.reactor_temperature_c,
                "pressure_bar": sensor_frame.pressure_bar,
                "moisture_percent": sensor_frame.moisture_percent,
                "gas_co_percent": sensor_frame.gas_co_percent,
                "gas_h2_percent": sensor_frame.gas_h2_percent,
                "gas_ch4_percent": sensor_frame.gas_ch4_percent,
                "gas_co2_percent": sensor_frame.gas_co2_percent,
                "oxygen_percent": sensor_frame.oxygen_percent,
                "vapor_flow_kg_h": sensor_frame.vapor_flow_kg_h,
                "feed_rate_kg_h": sensor_frame.feed_rate_kg_h,
                "electrical_power_kw": sensor_frame.electrical_power_kw,
                "vibration_index": sensor_frame.vibration_index,
                "ph_suspension": sensor_frame.ph_suspension,
                "conductivity_ms_cm": sensor_frame.conductivity_ms_cm,
            },
            control_command=asdict(command),
            observed_quality_score=float(quality["quality_score_percent"]),
        )
        self.memory.store(memory_record)

        command_dict = asdict(command)
        command_dict["timestamp"] = command.timestamp.isoformat()

        return {
            "interpretation": interpretation,
            "formulation": formulation.to_dict(),
            "control_command": command_dict,
            "quality_prediction": quality,
            "technical_report": report,
            "memory_record_id": memory_record.record_id,
        }
