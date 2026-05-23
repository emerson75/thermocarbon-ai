import random
from datetime import datetime
from core.models import SensorFrame

class SensorSimulator:
    def __init__(self, base_temp=713.0, base_pressure=1.1):
        self.base_temp = base_temp
        self.base_pressure = base_pressure

    def generate_frame(self) -> SensorFrame:
        """Gera uma leitura de sensores com pequenas flutuações aleatórias."""
        temp = self.base_temp + random.uniform(-15.0, 15.0)
        pressure = self.base_pressure + random.uniform(-0.1, 0.1)
        moisture = 34.8 + random.uniform(-2.0, 2.0)
        
        gas_co = 18.0 + random.uniform(-1.0, 1.0)
        gas_h2 = 22.0 + random.uniform(-1.5, 1.5)
        gas_ch4 = 6.5 + random.uniform(-0.5, 0.5)
        gas_co2 = 12.0 + random.uniform(-1.0, 1.0)
        
        oxygen = 1.4 + random.uniform(-0.2, 0.5)
        vapor_flow = 10.5 + random.uniform(-0.5, 0.5)
        feed_rate = 48.0 + random.uniform(-2.0, 2.0)
        power = 18.0 + random.uniform(-0.5, 0.5)
        vibration = 2.1 + random.uniform(-0.3, 0.8)
        
        return SensorFrame(
            timestamp=datetime.utcnow(),
            reactor_temperature_c=round(temp, 2),
            pressure_bar=round(pressure, 2),
            moisture_percent=round(moisture, 2),
            gas_co_percent=round(gas_co, 2),
            gas_h2_percent=round(gas_h2, 2),
            gas_ch4_percent=round(gas_ch4, 2),
            gas_co2_percent=round(gas_co2, 2),
            oxygen_percent=round(oxygen, 2),
            vapor_flow_kg_h=round(vapor_flow, 2),
            feed_rate_kg_h=round(feed_rate, 2),
            electrical_power_kw=round(power, 2),
            vibration_index=round(vibration, 2),
            ph_suspension=10.19,
            conductivity_ms_cm=3.4,
        )
