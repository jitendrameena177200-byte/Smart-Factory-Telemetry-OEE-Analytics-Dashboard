import os
import pandas as pd
from scripts.generate_factory_data import generate_data

def main():
    print("==================================================")
    print("🏭 Smart Factory Telemetry & OEE Analytics Engine")
    print("==================================================
")
    
    csv_path = "data/factory_telemetry.csv"
    if not os.path.exists(csv_path):
        generate_data()
        
    df = pd.read_csv(csv_path)
    print(f"Successfully loaded {len(df)} operational telemetry logs.
")
    
    avg_oee = df["OEE_Pct"].mean()
    total_output = df["Actual_Qty"].sum()
    total_downtime_hrs = df["Downtime_Minutes"].sum() / 60.0
    
    print("--- 📊 Executive KPI Summary ---")
    print(f"Total Factory Output : {total_output:,} units")
    print(f"Factory Average OEE  : {avg_oee:.2f}%")
    print(f"Total Downtime Hours : {total_downtime_hrs:,.2f} hrs
")

if __name__ == "__main__":
    main()
