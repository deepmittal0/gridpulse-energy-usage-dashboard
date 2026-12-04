-- Calculate metered consumption between readings.
SELECT meter,end_kwh-start_kwh AS interval_kwh
FROM observations
ORDER BY interval_kwh DESC;
