import duckdb
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------------------------
# 0) PATHS
# ---------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "nyc_taxi_sample_10000.csv")

RESULTS_DIR = os.path.join(BASE_DIR, "results")
os.makedirs(RESULTS_DIR, exist_ok=True)

REPORT_PATH = os.path.join(RESULTS_DIR, "report.txt")

print("Data path being used:", DATA_PATH)

con = duckdb.connect()

# ---------------------------
# 1) LOAD DATA
# ---------------------------
con.execute(f"""
    CREATE OR REPLACE TABLE taxi AS
    SELECT
        lpep_pickup_datetime AS pickup_dt,
        lpep_dropoff_datetime AS dropoff_dt,
        trip_distance AS distance,
        payment_type,
        trip_type
    FROM read_csv_auto('{DATA_PATH}');
""")

print("Taxi table loaded ✔")

# ---------------------------
# 2) ANALYSES
# ---------------------------

top_distances = con.execute("""
    SELECT distance, pickup_dt, dropoff_dt
    FROM taxi
    ORDER BY distance DESC
    LIMIT 10;
""").df()

avg_payment = con.execute("""
    SELECT payment_type,
           AVG(distance) AS avg_distance,
           COUNT(*) AS total_rides
    FROM taxi
    GROUP BY payment_type
    ORDER BY total_rides DESC;
""").df()

moving_avg = con.execute("""
    SELECT
        pickup_dt,
        distance,
        AVG(distance) OVER (ORDER BY pickup_dt ROWS BETWEEN 9 PRECEDING AND CURRENT ROW) AS moving_avg_10
    FROM taxi
    ORDER BY pickup_dt
    LIMIT 50;
""").df()

hourly_stats = con.execute("""
    SELECT
        EXTRACT(hour FROM pickup_dt) AS hour,
        COUNT(*) AS total_trips
    FROM taxi
    GROUP BY hour
    ORDER BY hour;
""").df()

# ---------------------------
# 3) SAVE RESULTS TO A CLEAN TEXT FILE
# ---------------------------

with open(REPORT_PATH, "w", encoding="utf-8") as f:
    
    f.write("===== TP4 - DuckDB NYC Taxi Analysis =====\n\n")

    f.write("### TOP 10 LONGEST TRIPS ###\n")
    f.write(top_distances.to_string(index=False))
    f.write("\n\n")

    f.write("### AVERAGE DISTANCE PER PAYMENT TYPE ###\n")
    f.write(avg_payment.to_string(index=False))
    f.write("\n\n")

    f.write("### MOVING AVERAGE (10 rows) ###\n")
    f.write(moving_avg.to_string(index=False))
    f.write("\n\n")

    f.write("### HOURLY STATS ###\n")
    f.write(hourly_stats.to_string(index=False))
    f.write("\n\n")

print(f"\n✔ Report saved here: {REPORT_PATH}")

# ---------------------------
# 4) PLOTS
# ---------------------------
PLOTS_DIR = os.path.join(BASE_DIR, "plots")
os.makedirs(PLOTS_DIR, exist_ok=True)

plt.figure(figsize=(10, 5))
plt.plot(hourly_stats["hour"], hourly_stats["total_trips"], marker="o")
plt.title("Hourly Trips")
plt.xlabel("Hour")
plt.ylabel("Number of Trips")
plt.xticks(range(24))
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "hourly_trips.png"))
plt.close()

print(f"✔ Plot saved here: {os.path.join(PLOTS_DIR,'hourly_trips.png')}")
