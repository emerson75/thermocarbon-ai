import time
import json
import os
from datetime import datetime
from core.engine import ThermoCarbonAI
from core.models import ProcessTargets, ProductType
from sensors.simulator import SensorSimulator

STATE_FILE = "state.json"

def run_orchestrator():
    print("Iniciando Orquestrador Contínuo ThermoCarbon AI...")
    ai_engine = ThermoCarbonAI()
    simulator = SensorSimulator()

    # Vamos assumir alguns targets padrão para o loop autônomo
    targets = ProcessTargets(
        product_type=ProductType.CARVAO_ATIVADO,
        target_surface_area_m2_g=1000.0,
        target_fixed_carbon_percent=42.0,
        target_moisture_percent=8.0,
        target_ash_percent_max=12.0,
        target_density_g_cm3=0.45,
        target_combustion_minutes=None,
    )

    feedstocks = ["Caroço de açaí", "Macaúba", "Casca de coco seco"]

    cycle_count = 0
    while True:
        try:
            cycle_count += 1
            # 1. Obter leitura dos sensores
            frame = simulator.generate_frame()
            
            # 2. Executar ciclo cognitivo da IA
            result = ai_engine.run_cycle(
                feedstock_names=feedstocks,
                targets=targets,
                sensor_frame=frame,
            )

            # 3. Adicionar meta-dados úteis para UI
            result["_meta"] = {
                "cycle_count": cycle_count,
                "timestamp": datetime.utcnow().isoformat(),
                "sensor_frame": {
                    "reactor_temperature_c": frame.reactor_temperature_c,
                    "pressure_bar": frame.pressure_bar,
                    "moisture_percent": frame.moisture_percent,
                    "oxygen_percent": frame.oxygen_percent
                }
            }

            # 4. Salvar estado
            with open(STATE_FILE, "w", encoding="utf-8") as f:
                json.dump(result, f, ensure_ascii=False, indent=2)

            print(f"[{datetime.utcnow().strftime('%H:%M:%S')}] Ciclo {cycle_count} concluído. Temp: {frame.reactor_temperature_c} °C")
            
            # Aguarda 5 segundos até o próximo ciclo
            time.sleep(5)
            
        except KeyboardInterrupt:
            print("Orquestrador interrompido pelo usuário.")
            break
        except Exception as e:
            print(f"Erro no ciclo: {e}")
            time.sleep(5)

if __name__ == "__main__":
    run_orchestrator()
