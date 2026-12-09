# Retail Data Engineering Pipeline

An end-to-end, portfolio-ready retail analytics pipeline built with **Python, PostgreSQL, SQL, Docker, and GitHub Actions**. It generates reproducible sample retail data, extracts CSV files, validates and transforms records, and loads a small star-schema warehouse for analytics.

> This is a data engineering project, not an AI/ML project. It does not require Gemini, OpenAI, or any paid API.

## Architecture

```text
Sample CSV files (orders, customers, products)
                 |
                 v
        Python extraction
                 |
                 v
  Validation + cleaning + enrichment
                 |
                 v
       PostgreSQL warehouse
       (dimensions + fact table)
                 |
                 v
       SQL business analytics
                 |
                 v
     Power BI / dashboard layer
```

## What it demonstrates

- Reproducible source-data generation for local practice.
- ETL pipeline separation: extract, transform, and load.
- Data-quality checks for missing IDs, invalid quantities, dates, and duplicate order lines.
- A dimensional model with customer, product, and date dimensions plus a sales fact table.
- Idempotent loading: rerunning the pipeline updates existing records instead of duplicating them.
- SQL analytics for revenue, monthly trends, top products, and customer value.
- Automated tests and CI checks.

## Tech stack

| Area | Technology |
|---|---|
| Language | Python 3.11+ |
| Transformation | pandas |
| Warehouse | PostgreSQL 16 |
| Database access | SQLAlchemy + psycopg2 |
| Local environment | Docker Compose |
| Testing | pytest |
| CI | GitHub Actions |
| Visualization | Power BI (connect to PostgreSQL or export query results) |

## Quick start

### 1. Clone and configure

```bash
git clone https://github.com/atharvnimbalkar2004-tech/retail-data-engineering-pipeline.git
cd retail-data-engineering-pipeline
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies and create your environment file:

```bash
pip install -r requirements.txt
cp .env.example .env
```

On Windows Command Prompt, use `copy .env.example .env` instead of `cp`.

### 2. Start PostgreSQL

```bash
docker compose up -d db
```

The local database is available on `localhost:5432`. Default development credentials are in `.env.example`; change them before using this setup beyond local development.

### 3. Generate sample data

```bash
python -m src.generate_sample_data
```

This creates CSV files under `data/raw/`. The data is synthetic and contains no personal customer information.

### 4. Run the ETL pipeline

```bash
python -m src.pipeline
```

The pipeline creates the warehouse tables, runs quality checks, and loads the data into PostgreSQL.

### 5. Run tests

```bash
pytest
```

## Useful SQL queries

Run the scripts in `sql/analytics/` using pgAdmin, DBeaver, or `psql`. They cover monthly revenue, best-selling products, and customer lifetime value.

## Project layout

```text
retail-data-engineering-pipeline/
├── .github/workflows/ci.yml
├── data/raw/                 # Generated CSV input (not committed)
├── docs/                     # Architecture and data dictionary
├── sql/                      # Warehouse schema and analytics queries
├── src/                      # Python ETL modules
├── tests/                    # Unit tests
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Data model

- `dim_customer`: one row per customer.
- `dim_product`: one row per product.
- `dim_date`: one row per calendar date represented in the source orders.
- `fact_sales`: one row per order line, with quantity, unit price, discount, and net sales amount.

See [docs/data_model.md](docs/data_model.md) for the grain, keys, and relationships.

## Power BI

After loading data, connect Power BI Desktop to the PostgreSQL database (`localhost`, port `5432`, database `retail_dw`). Use `fact_sales` with the dimension tables to build revenue, order, product, and customer reports. A suggested dashboard layout is documented in `docs/power_bi_guide.md`.

## Important notes

- The included data generator creates fictional records for learning and demonstration.
- Never commit your real `.env` file, database passwords, or private data.
- This repository is intentionally built with conventional data engineering tools; no AI API key is needed.

## Roadmap

- [x] Define the pipeline architecture and warehouse model.
- [x] Build a reproducible sample-data generator and Python ETL.
- [x] Add data-quality tests and CI.
- [ ] Add incremental file ingestion and pipeline run metadata.
- [ ] Add a Power BI report and screenshots.

## Author

Atharv Nimbalkar — B.Tech Computer Engineering student building practical data engineering skills.
