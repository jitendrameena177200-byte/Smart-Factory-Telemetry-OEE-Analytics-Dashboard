# Power BI Configuration & DAX Formulas

### Essential DAX Formulas
```dax
Total Output = SUM(factory_telemetry[Actual_Qty])
Total Scrap = SUM(factory_telemetry[Defect_Qty])
Quality Rate (%) = DIVIDE(SUM(factory_telemetry[Good_Qty]), SUM(factory_telemetry[Actual_Qty]), 0)
Factory Avg OEE (%) = AVERAGE(factory_telemetry[OEE_Pct])
Downtime Hours = SUM(factory_telemetry[Downtime_Minutes]) / 60
```
