# End-to-End Retail Sales & Operations Analytics

An end-to-end data engineering and business intelligence project
demonstrating automated data generation, ETL processing, relational
data modeling, SQL analysis, and interactive Power BI reporting.

## Dashboard Preview

![Retail Analytics Dashboard](screenshots/dashboard.png)

## Project Overview

This project simulates the analytics workflow of a retail business
operating across four US regions.

The pipeline processes 2,037 synthetic source records containing
intentional data quality issues, transforms them into a dimensional
data model, and provides an interactive executive report for sales
and operational performance.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data generation and pipeline automation |
| Pandas | Data cleaning and transformation |
| SQLite | Relational data storage |
| SQL | Business analysis and validation |
| Power Query | Data ingestion and preparation |
| Power BI | Data modeling and visualization |
| DAX | Dynamic business metrics |
| Git / GitHub | Version control |

## Project Architecture

```mermaid
flowchart TD
    A[Python Data Generation] --> B[Raw CSV Files]
    B --> C[Pandas ETL Pipeline]
    C --> D[Data Cleaning and Validation]
    D --> E[SQLite Database]
    D --> F[Clean CSV Files]
    E --> G[SQL Analysis]
    F --> H[Power BI Semantic Model]
    H --> I[DAX Measures]
    I --> J[Interactive Report]
    G -. Validates .-> I
```

## Data Engineering Pipeline

- Generated reproducible synthetic retail datasets using Python.
- Automated extraction, transformation, and loading with pandas.
- Removed 37 duplicate source records.
- Handled missing values and invalid shipping durations.
- Standardized inconsistent date formats.
- Calculated revenue, gross profit, profit margins, and shipment flags.
- Implemented primary and foreign key validation.
- Implemented pipeline logging.
- Loaded processed datasets into SQLite.
- Exported analysis-ready CSV files for Power BI.

## Data Model

The project uses a star schema consisting of one fact table and
three dimension tables.

![Star Schema](screenshots/star_schema.png)

| Table | Type | Records |
|---|---|---:|
| fact_orders | Fact | 1,650 |
| dim_customers | Dimension | 300 |
| dim_products | Dimension | 50 |
| dim_date | Dimension | 365 |
| **Total** | | **2,365** |

The Power BI semantic model uses active one-to-many relationships
and single-direction filtering.

## SQL Analysis

SQL queries were developed to analyze:

- Overall business performance
- Revenue by product category
- Revenue and profitability by region
- Shipping performance by method
- Monthly sales trends

SQL calculations also provide an independent baseline for
validating Power BI DAX measures.

## Business Performance

| Key Performance Indicator | Result |
|---|---:|
| Total Revenue | $413,061.85 |
| Gross Profit | $120,727.61 |
| Gross Profit Margin | 29.23% |
| Total Orders | 1,650 |
| Late Shipment Rate | 26.60% |

## Key Analytical Findings

- Furniture generated the highest revenue at approximately $147.6K.
- Electronics generated approximately $126.3K in revenue.
- Standard shipping had a late shipment rate of 26.97%.
- Express shipping had a late shipment rate of 25.00%.
- 45 orders with unknown shipping status were preserved for sales
  analysis but excluded from shipping performance calculations.

These findings are based on synthetic data and demonstrate
analytical capabilities rather than actual business performance.

## Power BI Features

- Four dynamic DAX business measures
- Executive KPI cards
- Monthly revenue trend analysis
- Product category performance comparison
- Shipping performance analysis
- Interactive customer region slicer
- Interactive date range slicer
- Cross-filtering and contextual tooltips

## Running the Project

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Generate Source Data

```bash
python generate_data.py
```

### Execute the ETL Pipeline

```bash
python etl_pipeline.py
```

### Run SQL Analysis

```bash
python run_analysis.py
```

### Open the Power BI Report

Open `retail_sales_analytics.pbix` using Microsoft Power BI Desktop.

The report contains imported data and can be viewed immediately.
To refresh the report using regenerated CSV files, update the
Power Query source paths to point to the local `data/clean/`
directory if necessary.

## Future Improvements

- Incremental data loading
- PostgreSQL or cloud-based data storage
- Automated data quality testing
- Scheduled pipeline execution
- CI/CD integration
- Multi-year retail performance analysis

## Author

Holland Gilmore

Computer Science Graduate

Focused on data engineering, business intelligence, software development, and data analytics.