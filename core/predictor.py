from typing import Dict
from core.models import Formulation, ProcessTargets

class QualityPredictor:
    def predict_quality_score(
        self,
        formulation: Formulation,
        interpretation: Dict[str, float | str],
        targets: ProcessTargets,
    ) -> Dict[str, float | str]:
        conversion_index = float(interpretation["conversion_index"])
        surface_score = 0.5
        if targets.target_surface_area_m2_g:
            surface_score = min(
                1.0,
                formulation.predicted_surface_area_m2_g
                / targets.target_surface_area_m2_g,
            )

        ash_score = max(
            0.0,
            min(
                1.0,
                1
                - (
                    formulation.estimated_ash_percent
                    / max(1.0, targets.target_ash_percent_max * 1.8)
                ),
            ),
        )
        moisture_score = max(
            0.0,
            min(
                1.0,
                1
                - (
                    formulation.estimated_moisture_percent
                    / max(1.0, targets.target_moisture_percent * 2.2)
                ),
            ),
        )
        carbon_score = max(
            0.0,
            min(
                1.0,
                formulation.estimated_fixed_carbon_percent
                / max(1.0, targets.target_fixed_carbon_percent),
            ),
        )

        total_score = 100 * (
            0.30 * conversion_index
            + 0.25 * surface_score
            + 0.20 * carbon_score
            + 0.15 * ash_score
            + 0.10 * moisture_score
        )

        if total_score >= 85:
            classification = "excelente"
        elif total_score >= 70:
            classification = "adequado"
        elif total_score >= 55:
            classification = "exige_correcao"
        else:
            classification = "inadequado"

        return {
            "quality_score_percent": round(total_score, 2),
            "classification": classification,
            "surface_score": round(surface_score, 3),
            "ash_score": round(ash_score, 3),
            "moisture_score": round(moisture_score, 3),
            "carbon_score": round(carbon_score, 3),
        }
