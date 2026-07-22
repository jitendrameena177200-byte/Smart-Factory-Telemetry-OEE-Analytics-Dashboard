-- Smart Factory SQL Analytical Suite

-- 1. Factory Overview Metrics
SELECT 
    COUNT(DISTINCT Machine_ID) AS Total_Active_Machines,
    SUM(Actual_Qty) AS Total_Production_Output,
    SUM(Defect_Qty) AS Total_Scrap_Units,
    ROUND((SUM(Good_Qty)::NUMERIC / NULLIF(SUM(Actual_Qty), 0)) * 100, 2) AS Quality_Rate_Pct,
    ROUND(AVG(OEE_Pct), 2) AS Factory_Average_OEE
FROM factory_telemetry;

-- 2. Line Bottleneck Breakdown
SELECT 
    Line_Name,
    SUM(Downtime_Minutes) / 60.0 AS Downtime_Hours,
    ROUND(AVG(OEE_Pct), 2) AS Line_Avg_OEE
FROM factory_telemetry
GROUP BY Line_Name
ORDER BY Downtime_Hours DESC;
