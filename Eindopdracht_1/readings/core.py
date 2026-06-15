# --- Task A: classes ---
from datetime import datetime

class SensorReading:
    # YOUR CODE HERE
    def __init__(self, timestamp, value):
        # instance attributes (per-object state)
        self.timestamp = timestamp
        self.value = float(value)

    def as_dict(self):
        return "timestamp: {self.timestamp}, value: {self.value}"

class TemperatureReading(SensorReading):
    def __init__(self, timestamp, value, unit = "C"):
        super().__init__(timestamp, value)
        self.unit = unit

    def as_dict(self):
        return f"timestamp: {self.timestamp}, value: {self.value} {self.unit}."

    def to_fahrenheit(self):
        if self.unit == "F":
            return TemperatureReading(self.timestamp, self.value)
        else:
            FahrenheitValue = round(32 + self.value*(9/5), 2 )
            return TemperatureReading(timestamp=self.timestamp, value=FahrenheitValue, unit="F")

class PressureReading(SensorReading):
    # YOUR CODE HERE
    STANDARD_ATM = 1013.25
    def __init__(self, timestamp, value, unit = "hPa"):
        super().__init__(timestamp, value)
        self.unit = unit

    def as_dict(self):
        return f"timestamp: {self.timestamp}, value: {self.value} {self.unit}."

    def is_high(self):
        return (self.value> self.STANDARD_ATM)

# Quick smoke test (uncomment when implemented)
#t = TemperatureReading(datetime.now(), 20.0)
#print(t.as_dict())
#print(t.to_fahrenheit().as_dict())
#p = PressureReading(datetime.now(), 1200.0)
#print(p.is_high())