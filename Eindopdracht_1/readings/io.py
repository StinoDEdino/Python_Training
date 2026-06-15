from pathlib import Path
import csv
from .core import PressureReading, SensorReading, TemperatureReading

# --- Task C: error guarding ---
class InvalidReadingError(Exception):
    """Raised when save_readings receives a non-SensorReading."""

# Re-write save_readings / load_readings here with the new safeguards.
def save_readings(path, Readings):
    # YOUR CODE HERE — validate types, raise InvalidReadingError on bad input
    readings_text = []
    for reading in Readings:
        if isinstance(reading,SensorReading):
            readings_text.append(reading.as_dict())
        else:
            raise InvalidReadingError("Input is not a valid sensor reading.")
    with open("output_readings.csv", "w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerows(readings_text)

def load_readings(path):
    # YOUR CODE HERE — skip malformed rows, warn to stdout
    with open(path) as file_opened:
        lines = file_opened.readlines()
        for i, line in enumerate(lines[1::], start=1):
            try:
                strip = line.split(",")
                if strip[3][0:-1] == "Temp":
                    #print("dit werkt")
                    yield TemperatureReading(timestamp=strip[0],value=strip[1],unit=strip[2])
                elif strip[3][0:-1]== "Press":
                    #print("dit werkt")
                    yield PressureReading(strip[0], strip[1], strip[2])
            except:
                print(f"Input is niet correct op regel {i}: \n{line}")