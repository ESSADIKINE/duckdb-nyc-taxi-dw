# 📌 Modern Data Warehouse with DuckDB (NYC Taxi Analysis)

# 📋 Description
This project implements a **Modern Data Warehouse** prototype using **DuckDB**, a high-performance in-process SQL OLAP database. It demonstrates how to efficiently ingest, transform, and analyze large datasets (NYC Taxi ride data) on a local machine without the overhead of distributed systems like Spark or Hadoop.

The system performs advanced SQL analytics including **window functions**, **aggregations**, **materialized views**, and **time-series analysis**, visualizing the results to uncover insights about urban mobility and fare trends.

# 🎯 Objectives
*   **Demonstrate OLAP Capabilities**: Showcase DuckDB's columnar engine for analytical queries.
*   **Data Ingestion**: Efficiently load and process CSV/Parquet data.
*   **Advanced Analytics**: Perform complex SQL operations (Moving Averages, Ranking, Temporal Aggregation).
*   **Optimization**: Use Materialized Views to speed up recurrent queries.
*   **Visualization**: Generate actionable insights through plots and reports.

# 🧱 Architecture Overview

### High-Level Architecture
The project follows a streamlined **ELT (Extract, Load, Transform)** pattern optimized for local analytics:

1.  **Source Layer**: Raw data (CSV) resides in the local filesystem.
2.  **Compute & Storage Layer**: **DuckDB** acts as both the compute engine and storage layer (in-memory or disk-backed). It ingests raw data directly into SQL tables.
3.  **Application Layer**: **Python** scripts orchestrate the workflow, managing the database connection and bridging SQL results to analytical logic.
4.  **Presentation Layer**: **Pandas** and **Seaborn/Matplotlib** consume query results to generate static reports and visualizations.

### Modules & Components
*   **Ingestion Engine**: Uses DuckDB's `read_csv_auto` for high-speed schema inference and loading.
*   **Analytical Engine**: Executes SQL queries for business logic (e.g., "Top Distances", "Daily Revenue").
*   **Reporting Module**: Exports aggregated data to text reports and generates PNG charts.

# 🗂️ Folder & File Structure

| Path | Description |
| :--- | :--- |
| `root` | Project root directory. |
| ├── `data/` | Contains raw datasets (e.g., `nyc_taxi_sample_10000.csv`). |
| ├── `scripts/` | Python source code for analysis and ETL. |
| │   ├── `analysis.py` | Main script for generating plots and performing core analysis. |
| │   ├── `tp4_duckdb.py` | Alternative script generating a textual report (`report.txt`) and hourly stats. |
| ├── `plots/` | Generated visualizations (e.g., `.png` charts). |
| ├── `results/` | Generated text reports and data exports. |
| ├── `analysis_notebook.ipynb` | Jupyter Notebook for interactive exploration and prototyping. |
| ├── `requirements.txt` | Python dependencies. |
| └── `README.md` | Project documentation. |

# 🛠️ Technologies & Dependencies

*   **Core Engine**: `DuckDB` (In-process SQL OLAP database)
*   **Language**: `Python 3.x`
*   **Data Manipulation**: `Pandas`
*   **Visualization**: `Matplotlib`, `Seaborn`
*   **Environment**: Windows (also compatible with Linux/macOS)

# 🚀 How it Works (Execution Flow)

1.  **Setup**: The Python script initializes a DuckDB connection (in-memory or persistent).
2.  **Load**: Data is read from `data/nyc_taxi_sample_10000.csv` and loaded into the `taxi` table using `CREATE TABLE AS SELECT ... FROM read_csv_auto()`.
3.  **Analyze**:
    *   **Ranking**: Identifies top longest trips.
    *   **Grouping**: Calculates average distance by payment type.
    *   **Windowing**: Computes a 10-period moving average of fares.
    *   **TimeSeries**: Aggregates metrics by Day and Hour.
4.  **Materialize**: A `daily_summary_mv` table is created to store pre-computed daily aggregates for fast retrieval.
5.  **Visualize**: Query results are converted to Pandas DataFrames and plotted using Seaborn.
6.  **Report**: Final metrics are saved to `results/` and `plots/`.

# 📊 Features & Functionalities

*   **High-Performance Ingestion**: Automatic type inference and fast loading of CSV files.
*   **Trip Analysis**: extraction of extreme values (longest trips) and outliers.
*   **Payment Insights**: Correlation analysis between payment methods and trip distance.
*   **Trends Tracking**:
    *   **Moving Averages**: Smooths out volatility in fare prices using Window Functions (`AVG(...) OVER ...`).
    *   **Daily/Hourly Patterns**: Identifies peak usage times.
*   **Automated Reporting**: Generates a summary text report and a suite of charts automatically.

# 🗄️ Data Handling

*   **Input**: `nyc_taxi_sample_10000.csv`
    *   *Columns*: `lpep_pickup_datetime`, `lpep_dropoff_datetime`, `trip_distance`, `total_amount`, `payment_type`, etc.
*   **Processing**:
    *   Dates are cast/extracted (`CAST(datetime as DATE)`, `EXTRACT(hour from ...)`).
    *   Data is filtered and sorted in SQL.
*   **Output**: 
    *   `plots/hourly_trips.png`: Line chart of traffic per hour.
    *   `plots/daily_avg_fare.png`: Trends in pricing over time.
    *   `results/report.txt`: Summary of key metrics.

# 🧪 Testing / Validation

*   **Interactive Validation**: The `analysis_notebook.ipynb` allows step-by-step verification of queries and results.
*   **Sanity Checks**:
    *   *Top Distances*: Verifies if distances are within realistic bounds.
    *   *RowCount*: Implicit checks to ensure all 10,000 rows are loaded.

# 📷 Screenshots

### Architecture Diagram
> TODO: Insert Architecture Diagram Here (showing CSV -> DuckDB -> Python -> Plots)

### Daily Trips Visualization
> TODO: Insert Screenshot of `plots/daily_trips.png` Here

### Hourly Traffic Pattern
> TODO: Insert Screenshot of `plots/hourly_trips.png` Here

# 🧩 Code Snippets

**Loading Data efficiently with DuckDB:**
```python
con.execute(f"""
    CREATE OR REPLACE TABLE taxi AS
    SELECT *
    FROM read_csv_auto('data/nyc_taxi_sample_10000.csv');
""")
```

**Calculating Moving Average (Window Function):**
```sql
SELECT
    pickup_dt,
    distance,
    AVG(distance) OVER (
        ORDER BY pickup_dt 
        ROWS BETWEEN 9 PRECEDING AND CURRENT ROW
    ) AS moving_avg_10
FROM taxi
```

# 📈 Results / Outputs

*   **Daily Trends**: The analysis reveals fluctuations in taxi usage across different days.
*   **Payment correlation**: (Inferred) Credit card trips tend to have different distance distributions compared to cash trips.
*   **Hourly Peaks**: The hourly stats analysis typically reveals peak commute hours (morning/evening rush).

# ⚙️ Installation & Execution

### Prerequisites
*   Python 3.8+ installed.

### Installation
1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Execution
To run the full analysis and generate reports:
```bash
python scripts/tp4_duckdb.py
```
Or to run the alternative visualization script:
```bash
python scripts/analysis.py
```

# 🔐 Limitations / Challenges
*   **Dataset Size**: Currently limited to a 10k sample. DuckDB can handle millions of rows, but the sample restricts the depth of insights.
*   **Memory**: In-memory processing (`:memory:`) is fast but volatile. Large scale deployments should use a persistent DuckDB file (`.duckdb`).
*   **Data Quality**: No explicit cleaning pipeline (e.g., negative fares or zero distances) is currently implemented in the scripts.

# 🛣️ Future Improvements
*   **Scale Up**: Ingest the full NYC Taxi dataset (Parquet format recommended).
*   **Data Quality Checks**: Add a pre-processing step to filter invalid records.
*   **Dashboarding**: Integrate with Streamlit for an interactive BI dashboard.
*   **Geospatial**: Use DuckDB's spatial extension to plot pickup/dropoff coordinates on a map.

# 🏁 Conclusion
This project successfully demonstrates the power of **DuckDB** for modern local analytics. By leveraging columnar storage and vectorized execution, we achieve sophisticated SQL analytics on raw files with minimal setup. It serves as a solid foundation for building larger, personal Data Warehouses.
