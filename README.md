# energy_data
Collecting ASEAN energy data from the World Bank API using Python

# ASEAN Energy Data

This is a simple project using Python to collect data from an API. It pulls energy data for Indonesia, Malaysia, Thailand, Vietnam, the Philippines and Singapore, then saves it as a CSV file that can be opened in Excel.

The data covers access to electricity, electricity use per person, renewable energy share and energy use per person.

## How to run

```
python3 -m pip install requests
python3 electricity.py
```

The result is saved in `energy_asean.csv`.

## Data source

World Bank, World Development Indicators, licensed under CC BY 4.0. The MIT license in this repo applies to the code only.

## What I learned

How an API link is built, how to read JSON, and how to save data to CSV with Python.
