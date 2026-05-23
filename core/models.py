from dataclasses import dataclass, asdict
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional


class ProductType(str, Enum):
    CARVAO_ATIVADO = "carvao_ativado_tecnico"
    BIOCHAR = "biochar_agricola"
    CARVAO_ENERGETICO = "carvao_energetico_compactado"
    CARVAO_NARGUILE = "carvao_para_narguile"
    CARVAO_ADSORVENTE = "carvao_adsorvente_industrial"
    CARVAO_MICROPOROSO = "carvao_microporoso"
    COMPÓSITO_CARBONACEO = "composito_carbonaceo_mineral"


class BiomassClass(str, Enum):
    LIGNOCELULOSICA = "lignocelulosica"
    OLEAGINOSA = "oleaginosa"
    FIBROSA = "fibrosa"
    MINERAL_CARBONACEA = "mineral_carbonacea"
    LODO_SECO = "lodo_seco"
    MISTA = "mista"


@dataclass
class Feedstock:
    name: str
    scientific_name: Optional[str]
    biomass_class: BiomassClass
    moisture_percent: float
    fixed_carbon_percent: float
    volatile_matter_percent: float
    ash_percent: float
    oil_potential_percent: float
    lignocellulosic_index: float
    environmental_problem: str
    estimated_char_yield_g_per_kg: float

    def validate(self) -> None:
        numeric_values = [
            self.moisture_percent,
            self.fixed_carbon_percent,
            self.volatile_matter_percent,
            self.ash_percent,
            self.oil_potential_percent,
            self.lignocellulosic_index,
            self.estimated_char_yield_g_per_kg,
        ]
        if any(value < 0 for value in numeric_values):
            raise ValueError(
                f"Valores negativos não são permitidos para a matéria-prima {self.name}."
            )
        if self.moisture_percent > 95:
            raise ValueError(f"Umidade excessiva para operação direta: {self.name}.")


@dataclass
class SensorFrame:
    timestamp: datetime
    reactor_temperature_c: float
    pressure_bar: float
    moisture_percent: float
    gas_co_percent: float
    gas_h2_percent: float
    gas_ch4_percent: float
    gas_co2_percent: float
    oxygen_percent: float
    vapor_flow_kg_h: float
    feed_rate_kg_h: float
    electrical_power_kw: float
    vibration_index: float
    ph_suspension: Optional[float] = None
    conductivity_ms_cm: Optional[float] = None


@dataclass
class ProcessTargets:
    product_type: ProductType
    target_surface_area_m2_g: Optional[float]
    target_fixed_carbon_percent: float
    target_moisture_percent: float
    target_ash_percent_max: float
    target_density_g_cm3: Optional[float]
    target_combustion_minutes: Optional[float]


@dataclass
class FormulationComponent:
    name: str
    role: str
    mass_fraction_percent: float


@dataclass
class Formulation:
    formulation_id: str
    target_product: ProductType
    components: List[FormulationComponent]
    estimated_fixed_carbon_percent: float
    estimated_ash_percent: float
    estimated_moisture_percent: float
    estimated_oil_yield_percent: float
    estimated_char_yield_g_per_kg: float
    predicted_surface_area_m2_g: float
    technical_rationale: str

    def to_dict(self) -> Dict:
        return {
            "formulation_id": self.formulation_id,
            "target_product": self.target_product.value,
            "components": [asdict(component) for component in self.components],
            "estimated_fixed_carbon_percent": self.estimated_fixed_carbon_percent,
            "estimated_ash_percent": self.estimated_ash_percent,
            "estimated_moisture_percent": self.estimated_moisture_percent,
            "estimated_oil_yield_percent": self.estimated_oil_yield_percent,
            "estimated_char_yield_g_per_kg": self.estimated_char_yield_g_per_kg,
            "predicted_surface_area_m2_g": self.predicted_surface_area_m2_g,
            "technical_rationale": self.technical_rationale,
        }


@dataclass
class ControlCommand:
    command_id: str
    timestamp: datetime
    temperature_setpoint_c: float
    heating_rate_c_min: float
    vapor_flow_setpoint_kg_h: float
    feed_rate_setpoint_kg_h: float
    residence_time_min: float
    oxygen_limit_percent: float
    recirculation_percent: float
    corrective_action: str


@dataclass
class CognitiveMemoryRecord:
    record_id: str
    timestamp: datetime
    feedstock_names: List[str]
    product_type: ProductType
    formulation: Dict
    sensor_snapshot: Dict
    control_command: Dict
    observed_quality_score: Optional[float] = None
