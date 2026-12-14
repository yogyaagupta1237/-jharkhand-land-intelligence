# Jharkhand Village Land Intelligence

A starter project for organizing village-level land information in Jharkhand.

## Current status
This is an early prototype. It uses **fictional sample data** to demonstrate the workflow. It does not yet connect to government records, satellite imagery, or cadastral maps.

## Features
- Store village-level land-use figures
- Calculate total recorded area and land-use percentages
- Filter records by district
- Export a CSV report
- Clearly label the source and verification status of each record

## Project structure
```text
Jharkhand_Land_Intelligence/
├── data/
│   └── villages_sample.csv
├── modules/
│   ├── __init__.py
│   └── land_analysis.py
├── main.py
├── requirements.txt
└── README.md
```

## Setup (Windows PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

If PowerShell blocks activation, run the program using:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## Data fields
All area values in the sample CSV are in acres. Replace them only with sourced and verified values.

- `district`, `block`, `village`, `village_code`
- `agricultural_acres`, `forest_acres`, `barren_acres`
- `residential_acres`, `water_acres`, `other_acres`
- `data_source`, `verification_status`, `last_updated`

## Important data and privacy rules
- Sample figures and sample village names are illustrative, not official measurements.
- Do not treat barren or fallow land as legally available for development.
- Satellite imagery can estimate land cover; it cannot prove ownership or legal status.
- Add individual farmer/household records only from authorized records or consent-based surveys.
- Do not commit names, phone numbers, identity numbers, deed scans, account credentials, or other personal/sensitive data to a public repository.
- Keep any real personal or ownership-level dataset out of GitHub. Use access-controlled storage and aggregate results for public maps.

## Roadmap
1. Validate the village and administrative-boundary master list.
2. Add trusted land-use datasets with source dates and licensing notes.
3. Add authorized land-record integration.
4. Add geospatial boundaries and map visualization.
5. Add a Streamlit dashboard and field-survey workflow.
