
# Market Rates

### End-to-End Pricing Intelligence Data Platform

Market Rates is an end-to-end data engineering project designed to ingest, store, transform and analyse product pricing data across different markets.

The project demonstrates a modern cloud-based data platform using AWS, Python, dbt, Apache Airflow and Docker.

## Project Objectives

- Build automated data ingestion pipelines.
- Store raw data in Amazon S3.
- Load data into Amazon Redshift.
- Implement Bronze, Silver and Gold data layers.
- Transform data using dbt Core.
- Orchestrate workflows using Apache Airflow.
- Integrate dbt with Airflow using Astronomer Cosmos.
- Implement data quality checks and testing.
- Automate code validation using GitHub Actions.
- Follow professional Git branching and pull request workflows.

## Architecture

```text
Synthetic Pricing Data
          |
          v
     Python Ingestion
          |
          v
      Amazon S3
          |
          v
   Amazon Redshift
          |
          v
    Bronze Layer
          |
          v
      dbt Core
          |
          v
    Silver Layer
          |
          v
      dbt Core
          |
          v
     Gold Layer
          |
          v
 Pricing Analytics
```

Apache Airflow will orchestrate the ingestion
and transformation workflow, with Astronomer
Cosmos integrating dbt models into Airflow.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data generation and ingestion |
| Amazon S3 | Raw data storage |
| Amazon Redshift | Cloud data warehouse |
| dbt Core | Data transformation |
| Apache Airflow | Pipeline orchestration |
| Astronomer Cosmos | dbt and Airflow integration |
| Docker | Containerisation |
| PostgreSQL | Airflow metadata storage |
| Ansible | Environment configuration |
| Git and GitHub | Version control |
| GitHub Actions | CI/CD |

## Data Architecture

### Bronze
Raw pricing and product data loaded into Redshift.

### Silver
Cleaned, validated and standardised pricing data.

### Gold
Business-ready analytical models for pricing comparisons,
market trends and product-level analysis.

## Development Environment

The project is developed locally using:

- Windows 11
- WSL 2
- Ubuntu 24.04
- Visual Studio Code
- Docker Desktop

AWS services are used for cloud storage and data warehousing.

## Repository Structure

The repository will contain:

- `ingestion/` - Python ingestion scripts
- `dbt/` - dbt project and SQL models
- `airflow/` - DAGs and orchestration
- `docker/` - Docker configuration
- `ansible/` - Environment automation
- `tests/` - Data quality and application tests
- `.github/workflows/` - CI/CD workflows
- `docs/` - Technical documentation

## Git Workflow

Development will follow a collaborative workflow:

1. Create a feature branch.
2. Implement changes.
3. Run tests.
4. Commit and push changes.
5. Open a Pull Request.
6. Review and merge into main.

## Project Status

**Status: In Development**

This project uses synthetic pricing data and a personal AWS account.
No company data or credentials are used.
