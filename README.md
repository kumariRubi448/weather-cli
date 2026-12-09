# Weather CLI

A command-line tool that fetches the current weather for a city
using the Open-Meteo API and saves each result to a CSV file.

## Setup

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```
python weather.py Delhi
python weather.py "New Delhi"
```

## Example output

```
Delhi, India: 24.1 °C, wind 8.3 km/h
Saved to weather_report.csv
```