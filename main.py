from pathlib import Path
from modules.land_analysis import load_village_data, add_land_percentages, district_summary

DATA_FILE = Path("data") / "villages_sample.csv"
EXPORT_DIR = Path("exports")

def main():
    villages = load_village_data(str(DATA_FILE))
    villages = add_land_percentages(villages)

    print("\nJHARKHAND VILLAGE LAND INTELLIGENCE")
    print("Prototype dataset only — sample figures are fictional.\n")

    columns = [
        "district", "village", "total_recorded_acres",
        "agricultural_percent", "forest_percent",
        "barren_percent", "verification_status"
    ]
    print(villages[columns].to_string(index=False))

    print("\nDISTRICT SUMMARY")
    print(district_summary(villages).to_string(index=False))

    EXPORT_DIR.mkdir(exist_ok=True)
    output_file = EXPORT_DIR / "village_land_report.csv"
    villages.to_csv(output_file, index=False)
    print(f"\nReport saved to: {output_file}")

if __name__ == "__main__":
    main()
