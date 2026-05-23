from typing import List
from statistics import mean
import uuid
from core.models import Feedstock, ProcessTargets, Formulation, FormulationComponent, ProductType

class FormulationEngine:
    def create_formulation(
        self, feedstocks: List[Feedstock], targets: ProcessTargets
    ) -> Formulation:
        if not feedstocks:
            raise ValueError("A formulação exige ao menos uma matéria-prima.")

        avg_fixed_carbon = mean(item.fixed_carbon_percent for item in feedstocks)
        avg_ash = mean(item.ash_percent for item in feedstocks)
        avg_moisture = mean(item.moisture_percent for item in feedstocks)
        avg_oil = mean(item.oil_potential_percent for item in feedstocks)
        avg_char_yield = mean(item.estimated_char_yield_g_per_kg for item in feedstocks)
        avg_ligno = mean(item.lignocellulosic_index for item in feedstocks)

        components = self._balance_components(
            feedstocks, avg_fixed_carbon, avg_ash, avg_moisture, targets
        )
        predicted_surface = self._predict_surface_area(
            avg_fixed_carbon, avg_ash, avg_moisture, avg_ligno, targets
        )
        rationale = self._build_rationale(
            feedstocks,
            targets,
            avg_fixed_carbon,
            avg_ash,
            avg_moisture,
            predicted_surface,
        )

        return Formulation(
            formulation_id=f"TC-AI-FORM-{uuid.uuid4().hex[:10].upper()}",
            target_product=targets.product_type,
            components=components,
            estimated_fixed_carbon_percent=round(avg_fixed_carbon, 2),
            estimated_ash_percent=round(avg_ash, 2),
            estimated_moisture_percent=round(avg_moisture, 2),
            estimated_oil_yield_percent=round(avg_oil, 2),
            estimated_char_yield_g_per_kg=round(avg_char_yield, 2),
            predicted_surface_area_m2_g=round(predicted_surface, 2),
            technical_rationale=rationale,
        )

    def _balance_components(
        self,
        feedstocks: List[Feedstock],
        avg_fixed_carbon: float,
        avg_ash: float,
        avg_moisture: float,
        targets: ProcessTargets,
    ) -> List[FormulationComponent]:
        base_fraction = 70.0
        carbon_reinforcement = 0.0
        mineral_control = 0.0
        binder = 0.0
        porosity_modulator = 0.0
        moisture_conditioning = 0.0

        if avg_fixed_carbon < targets.target_fixed_carbon_percent:
            carbon_reinforcement = min(
                18.0, targets.target_fixed_carbon_percent - avg_fixed_carbon
            )
            base_fraction -= carbon_reinforcement * 0.45

        if avg_ash > targets.target_ash_percent_max:
            mineral_control = min(10.0, avg_ash - targets.target_ash_percent_max)
            base_fraction -= mineral_control * 0.40

        if targets.product_type in {
            ProductType.CARVAO_NARGUILE,
            ProductType.CARVAO_ENERGETICO,
        }:
            binder = 8.0
            base_fraction -= 5.0
        elif targets.product_type in {
            ProductType.CARVAO_ATIVADO,
            ProductType.CARVAO_ADSORVENTE,
            ProductType.CARVAO_MICROPOROSO,
        }:
            porosity_modulator = 10.0
            base_fraction -= 7.0

        if avg_moisture > targets.target_moisture_percent:
            moisture_conditioning = min(
                8.0, (avg_moisture - targets.target_moisture_percent) * 0.20
            )
            base_fraction -= moisture_conditioning * 0.30

        per_feedstock = max(5.0, base_fraction / len(feedstocks))
        components = [
            FormulationComponent(
                item.name, "matriz carbonácea primária", round(per_feedstock, 2)
            )
            for item in feedstocks
        ]

        if carbon_reinforcement > 0:
            components.append(
                FormulationComponent(
                    "Biochar micronizado de alta pureza",
                    "reforço de carbono fixo e estabilidade térmica",
                    round(carbon_reinforcement, 2),
                )
            )
        if mineral_control > 0:
            components.append(
                FormulationComponent(
                    "Fibra lignocelulósica seca corrigida",
                    "diluição mineral e reconstrução da matriz carbonizável",
                    round(mineral_control, 2),
                )
            )
        if binder > 0:
            components.append(
                FormulationComponent(
                    "Amido vegetal técnico",
                    "ligante carbonizável para compactação e resistência mecânica",
                    round(binder, 2),
                )
            )
        if porosity_modulator > 0:
            components.append(
                FormulationComponent(
                    "Modulador físico de porosidade",
                    "indução controlada de micro e mesoporos",
                    round(porosity_modulator, 2),
                )
            )
        if moisture_conditioning > 0:
            components.append(
                FormulationComponent(
                    "Condicionamento térmico-hídrico inteligente",
                    "redução funcional da umidade e estabilização da massa",
                    round(moisture_conditioning, 2),
                )
            )

        total = sum(component.mass_fraction_percent for component in components)
        if total <= 0:
            raise ValueError("Formulação inválida: fração total nula.")
        for component in components:
            component.mass_fraction_percent = round(
                component.mass_fraction_percent * 100 / total, 2
            )
        return components

    def _predict_surface_area(
        self,
        fixed_carbon: float,
        ash: float,
        moisture: float,
        ligno: float,
        targets: ProcessTargets,
    ) -> float:
        base = 350 + fixed_carbon * 12 + ligno * 280 - ash * 8 - moisture * 3
        if targets.product_type in {
            ProductType.CARVAO_ATIVADO,
            ProductType.CARVAO_ADSORVENTE,
            ProductType.CARVAO_MICROPOROSO,
        }:
            base *= 1.55
        if targets.product_type == ProductType.BIOCHAR:
            base *= 0.75
        if targets.product_type == ProductType.CARVAO_NARGUILE:
            base *= 0.55
        return max(120.0, min(1500.0, base))

    def _build_rationale(
        self,
        feedstocks: List[Feedstock],
        targets: ProcessTargets,
        fixed_carbon: float,
        ash: float,
        moisture: float,
        surface: float,
    ) -> str:
        names = ", ".join(item.name for item in feedstocks)
        return (
            f"A formulação foi gerada pela THERMOCARBON AI® considerando a combinação das matrizes {names}, "
            f"com carbono fixo médio estimado de {fixed_carbon:.2f}%, cinzas de {ash:.2f}% e umidade de {moisture:.2f}%. "
            f"O produto-alvo é {targets.product_type.value}, exigindo equilíbrio entre estabilidade térmica, formação carbonácea, "
            f"controle mineral e desenvolvimento estrutural de porosidade. A área superficial predita é de aproximadamente "
            f"{surface:.2f} m²/g, valor estimado pelo modelo interno de correlação entre carbono fixo, índice lignocelulósico, "
            f"umidade, cinzas e objetivo funcional do material."
        )
