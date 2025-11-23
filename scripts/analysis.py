import duckdb
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Ensure plots directory exists
if not os.path.exists('plots'):
    os.makedirs('plots')

# Initialize DuckDB connection
con = duckdb.connect(database=':memory:')

# Load data
print("Loading data...")
# Assuming the file is in data/nyc_taxi_sample_10000.csv based on previous exploration
# The user prompt mentioned 'read_parquet', but the file I saw is 'csv'. 
# I will use read_csv_auto for the CSV file I found.
con.execute("CREATE TABLE taxi AS SELECT * FROM read_csv_auto('data/nyc_taxi_sample_10000.csv')")

# 1. Top Distances
print("Querying Top Distances...")
top_distances = con.execute("SELECT trip_distance FROM taxi ORDER BY trip_distance DESC LIMIT 10").fetchdf()
print(top_distances)

# 2. Avg Distance by Payment Type
print("Querying Avg Distance by Payment Type...")
avg_dist_payment = con.execute("""
    SELECT payment_type, AVG(trip_distance) as avg_distance 
    FROM taxi 
    GROUP BY payment_type
    ORDER BY avg_distance DESC
""").fetchdf()
print(avg_dist_payment)

# Plot Avg Distance by Payment Type
plt.figure(figsize=(10, 6))
sns.barplot(x='payment_type', y='avg_distance', data=avg_dist_payment)
plt.title('Distance Moyenne par Type de Paiement')
plt.xlabel('Type de Paiement')
plt.ylabel('Distance Moyenne (miles)')
plt.savefig('plots/avg_distance_payment.png')
plt.close()

# 3. Moving Average (Window Function)
print("Querying Moving Average...")
# Moving average of total_amount over 10 rows ordered by pickup_datetime
moving_avg = con.execute("""
    SELECT 
        lpep_pickup_datetime,
        total_amount,
        AVG(total_amount) OVER (ORDER BY lpep_pickup_datetime ROWS BETWEEN 9 PRECEDING AND CURRENT ROW) as moving_avg_amount
    FROM taxi
    LIMIT 20
""").fetchdf()
print(moving_avg)

# 4. Daily Aggregations
print("Querying Daily Aggregations...")
daily_agg = con.execute("""
    SELECT 
        CAST(lpep_pickup_datetime AS DATE) as pickup_day,
        COUNT(*) as total_trips,
        AVG(total_amount) as avg_fare
    FROM taxi
    GROUP BY pickup_day
    ORDER BY pickup_day
""").fetchdf()
print(daily_agg)

# Plot Daily Trips
plt.figure(figsize=(12, 6))
sns.lineplot(x='pickup_day', y='total_trips', data=daily_agg)
plt.title('Nombre Total de Trajets par Jour')
plt.xlabel('Date')
plt.ylabel('Nombre de Trajets')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('plots/daily_trips.png')
plt.close()

# Plot Daily Avg Fare
plt.figure(figsize=(12, 6))
sns.lineplot(x='pickup_day', y='avg_fare', data=daily_agg, color='orange')
plt.title('Montant Moyen des Courses par Jour')
plt.xlabel('Date')
plt.ylabel('Montant Moyen ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('plots/daily_avg_fare.png')
plt.close()

# 5. Materialized View
print("Creating Materialized View...")
# DuckDB doesn't support 'CREATE MATERIALIZED VIEW' in the same way as some other DBs in all versions, 
# but 'CREATE TABLE ... AS' acts similarly for a snapshot, or we can use a VIEW.
# The prompt asks for "Création d’une vue matérialisée", usually implies a persistent pre-calculated view.
# In DuckDB, we can create a table as a materialized view for this exercise.
con.execute("""
    CREATE TABLE daily_summary_mv AS 
    SELECT 
        CAST(lpep_pickup_datetime AS DATE) as day,
        COUNT(*) as trip_count,
        AVG(total_amount) as avg_amount
    FROM taxi
    GROUP BY day
""")
print("Materialized view 'daily_summary_mv' created.")

# Verify MV
print(con.execute("SELECT * FROM daily_summary_mv ORDER BY day LIMIT 5").fetchdf())

print("Analysis complete. Plots saved to 'plots/' directory.")
