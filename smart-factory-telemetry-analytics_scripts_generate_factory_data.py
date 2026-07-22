import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_data():
    np.random.seed(42)
    start_date = datetime.now() - timedelta(days=90)
    
    machines = [f"Machine-{i:02d}" for i in range(1, 9)]
    lines = ["Assembly Line Alpha", "Assembly Line Beta", "Machining Line 1"]
    
    data = []
    for h in range(90 * 24):
        dt = start_date + timedelta(hours=h)
        shift = "Morning" if 6 <= dt.hour < 14 else ("Afternoon" if 14 <= dt.hour < 22 else "Night")
        
        for m in machines:
            line = lines[hash(m) % len(lines)]
            planned_qty = np.random.randint(180, 220)
            
            downtime_min = 0
            if np.random.rand() < 0.12:
                downtime_min = np.random.randint(5, 45)
                
            eff = (60 - downtime_min) / 60.0
            actual_qty = int(planned_qty * eff * np.random.uniform(0.92, 1.0))
            defects = int(actual_qty * np.random.uniform(0.01, 0.05)) if actual_qty > 0 else 0
            good_qty = actual_qty - defects
            
            avail = eff
            perf = actual_qty / planned_qty if planned_qty > 0 else 0
            qual = good_qty / actual_qty if actual_qty > 0 else 0
            oee = round(avail * perf * qual * 100, 2)
            
            data.append({
                "Timestamp": dt.strftime("%Y-%m-%d %H:00:00"),
                "Machine_ID": m,
                "Line_Name": line,
                "Shift": shift,
                "Planned_Qty": planned_qty,
                "Actual_Qty": actual_qty,
                "Good_Qty": good_qty,
                "Defect_Qty": defects,
                "Downtime_Minutes": downtime_min,
                "OEE_Pct": min(oee, 100.0)
            })
            
    df = pd.DataFrame(data)
    df.to_csv("data/factory_telemetry.csv", index=False)
    print(f"Factory data generated: {len(df)} records in 'data/factory_telemetry.csv'")

if __name__ == "__main__":
    generate_data()
