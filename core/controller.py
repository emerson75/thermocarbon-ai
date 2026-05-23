from typing import Dict
import uuid
from datetime import datetime
from core.models import Formulation, ProcessTargets, ControlCommand, ProductType

class ProcessController:
    def generate_command(
        self,
        formulation: Formulation,
        interpretation: Dict[str, float | str],
        targets: ProcessTargets,
    ) -> ControlCommand:
        state = str(interpretation["process_state"])
        conversion_index = float(interpretation["conversion_index"])
        moisture_risk = float(interpretation["moisture_risk"])
        oxygen_risk = float(interpretation["oxygen_risk"])

        base_temperature = self._base_temperature(targets.product_type)
        heating_rate = 8.0
        vapor_flow = 12.0
        feed_rate = 50.0
        residence_time = 75.0
        oxygen_limit = 2.0
        recirculation = 35.0
        corrective_action = "manter regime adaptativo estável"

        if state == "excesso_umidade":
            heating_rate = 5.0
            vapor_flow = 16.0
            residence_time += 20.0
            corrective_action = "ativar balanço hídrico funcional, elevar gestão de vapor e reduzir taxa de alimentação"
        elif state == "risco_oxidativo":
            oxygen_limit = 0.8
            recirculation = 55.0
            heating_rate = 4.0
            corrective_action = "reduzir oxigênio livre, aumentar recirculação gasosa e estabilizar atmosfera interna"
        elif conversion_index < 0.50:
            base_temperature += 45
            residence_time += 15
            heating_rate = 6.0
            corrective_action = (
                "elevar energia útil e ampliar tempo de residência molecular"
            )
        elif conversion_index > 0.82:
            base_temperature -= 20
            recirculation = 40.0
            corrective_action = (
                "otimizar economia energética e preservar estrutura porosa em formação"
            )

        if formulation.estimated_ash_percent > targets.target_ash_percent_max:
            vapor_flow += 4.0
            residence_time += 10.0
            corrective_action += (
                "; aplicar correção para matriz de elevada carga mineral"
            )

        if moisture_risk > 0.60:
            feed_rate *= 0.78
        if oxygen_risk > 0.50:
            feed_rate *= 0.85

        return ControlCommand(
            command_id=f"TC-AI-CMD-{uuid.uuid4().hex[:10].upper()}",
            timestamp=datetime.utcnow(),
            temperature_setpoint_c=round(base_temperature, 2),
            heating_rate_c_min=round(heating_rate, 2),
            vapor_flow_setpoint_kg_h=round(vapor_flow, 2),
            feed_rate_setpoint_kg_h=round(feed_rate, 2),
            residence_time_min=round(residence_time, 2),
            oxygen_limit_percent=round(oxygen_limit, 2),
            recirculation_percent=round(recirculation, 2),
            corrective_action=corrective_action,
        )

    def _base_temperature(self, product_type: ProductType) -> float:
        values = {
            ProductType.CARVAO_ATIVADO: 780.0,
            ProductType.CARVAO_ADSORVENTE: 760.0,
            ProductType.CARVAO_MICROPOROSO: 820.0,
            ProductType.BIOCHAR: 520.0,
            ProductType.CARVAO_ENERGETICO: 650.0,
            ProductType.CARVAO_NARGUILE: 620.0,
            ProductType.COMPÓSITO_CARBONACEO: 700.0,
        }
        return values[product_type]
