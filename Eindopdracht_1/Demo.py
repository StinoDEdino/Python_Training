import csv
from readings import load_readings, TemperatureReading, PressureReading
from pathlib import Path

#First make sure the filepath exists. 
DATA_DIR = Path("datasets")
if not DATA_DIR.exists():
    DATA_DIR = Path("..") / "datasets"

assert DATA_DIR.exists(), (
    f"Could not find a datasets folder at {DATA_DIR.resolve()}. "
    "Place this notebook next to the datasets/ folder shipped with the training."
)

file_source = DATA_DIR / "sensor_readings.csv"
#file_output = DATA_DIR/sensor_output.csv

for i, reading in enumerate(load_readings(file_source)):
    if isinstance(reading, TemperatureReading):
        reading_InFahrenheit = reading.to_fahrenheit()
        print(reading_InFahrenheit.as_dict())

print("\n".join(reading_InFahrenheit))