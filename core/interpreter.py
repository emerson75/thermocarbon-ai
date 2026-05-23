from typing import Dict
from core.models import SensorFrame

class SensorInterpreter:
    def interpret(self, frame: SensorFrame) -> Dict[str, float | str]:
        gas_energy_index = (
            frame.gas_co_percent * 0.35
            + frame.gas_h2_percent * 0.45
            + frame.gas_ch4_percent * 0.55
            - frame.gas_co2_percent * 0.12
        )
        thermal_stability = max(
            0.0, min(1.0, 1 - abs(frame.reactor_temperature_c - 720) / 720)
        )
        moisture_risk = max(0.0, min(1.0, frame.moisture_percent / 60))
        oxygen_risk = max(0.0, min(1.0, frame.oxygen_percent / 8))
        vibration_risk = max(0.0, min(1.0, frame.vibration_index / 10))
        conversion_index = max(
            0.0,
            min(
                1.0,
                0.45 * thermal_stability
                + 0.25 * gas_energy_index / 30
                + 0.20 * (1 - moisture_risk)
                + 0.10 * (1 - oxygen_risk),
            ),
        )

        if oxygen_risk > 0.70:
            state = "risco_oxidativo"
        elif moisture_risk > 0.75:
            state = "excesso_umidade"
        elif conversion_index > 0.78:
            state = "conversao_estavel"
        elif frame.reactor_temperature_c < 450:
            state = "aquecimento_inicial"
        else:
            state = "conversao_intermediaria"

        return {
            "gas_energy_index": round(gas_energy_index, 3),
            "thermal_stability": round(thermal_stability, 3),
            "moisture_risk": round(moisture_risk, 3),
            "oxygen_risk": round(oxygen_risk, 3),
            "vibration_risk": round(vibration_risk, 3),
            "conversion_index": round(conversion_index, 3),
            "process_state": state,
        }
