from typing import Dict, List
from datetime import datetime
from core.models import Feedstock, ProcessTargets, Formulation, ControlCommand

class TechnicalReportGenerator:
    def generate(
        self,
        feedstocks: List[Feedstock],
        targets: ProcessTargets,
        formulation: Formulation,
        interpretation: Dict[str, float | str],
        command: ControlCommand,
        quality: Dict[str, float | str],
    ) -> str:
        feedstock_text = "; ".join(
            f"{item.name} ({item.scientific_name or 'sem nome científico informado'}), classe {item.biomass_class.value}, problema ambiental: {item.environmental_problem}"
            for item in feedstocks
        )
        component_text = "; ".join(
            f"{component.name}: {component.mass_fraction_percent:.2f}% como {component.role}"
            for component in formulation.components
        )
        return f"""
RELATÓRIO TÉCNICO AUTOMÁTICO — THERMOCARBON AI®
Arquitetura Cognitiva de Reengenharia Molecular Carbonácea
Data UTC: {datetime.utcnow().isoformat()}

A THERMOCARBON AI® executou ciclo de interpretação multissensorial, formulação adaptativa, previsão de qualidade e comando termoenergético autônomo para produção de {targets.product_type.value}. As matérias-primas interpretadas foram: {feedstock_text}.

A formulação cognitiva gerada recebeu o identificador {formulation.formulation_id} e foi composta por: {component_text}. O modelo estimou carbono fixo de {formulation.estimated_fixed_carbon_percent:.2f}%, teor de cinzas de {formulation.estimated_ash_percent:.2f}%, umidade média de {formulation.estimated_moisture_percent:.2f}%, rendimento oleaginoso potencial de {formulation.estimated_oil_yield_percent:.2f}% e rendimento carbonáceo estimado de {formulation.estimated_char_yield_g_per_kg:.2f} g/kg.

A área superficial prevista para o material final foi de {formulation.predicted_surface_area_m2_g:.2f} m²/g. A justificativa técnica da formulação foi a seguinte: {formulation.technical_rationale}

A interpretação do estado operacional indicou o estado cognitivo "{interpretation["process_state"]}", com índice de conversão de {interpretation["conversion_index"]}, índice energético gasoso de {interpretation["gas_energy_index"]}, risco hídrico de {interpretation["moisture_risk"]} e risco oxidativo de {interpretation["oxygen_risk"]}.

O comando autônomo gerado pelo controlador cognitivo {command.command_id} definiu temperatura-alvo de {command.temperature_setpoint_c:.2f} °C, taxa de aquecimento de {command.heating_rate_c_min:.2f} °C/min, fluxo de vapor de {command.vapor_flow_setpoint_kg_h:.2f} kg/h, alimentação de {command.feed_rate_setpoint_kg_h:.2f} kg/h, tempo de residência molecular de {command.residence_time_min:.2f} minutos, limite de oxigênio de {command.oxygen_limit_percent:.2f}% e recirculação gasosa de {command.recirculation_percent:.2f}%. A ação corretiva recomendada foi: {command.corrective_action}.

A predição de qualidade final indicou pontuação de {quality["quality_score_percent"]}%, com classificação técnica "{quality["classification"]}". Esse resultado representa uma estimativa computacional baseada em correlação entre formulação, carbono fixo, cinzas, umidade, área superficial prevista e estabilidade do estado operacional.
""".strip()
