# Snowflake + dbt + Airflow Data Pipeline

An end-to-end Data Engineering project that demonstrates how to load raw data into **Snowflake**, transform and test it using **dbt Core**, and orchestrate the workflow using **Apache Airflow**.

---

## Architecture

![Pipeline Architecture](images/pipeline_architecture.png)

The pipeline follows this workflow:

**CSV Files → Snowflake Raw Layer → dbt Staging Models → Mart / Fact Model → dbt Tests**

Apache Airflow orchestrates the dbt workflow:

**dbt_run → dbt_test**

---

## Technologies

- Snowflake
- dbt Core
- Apache Airflow
- SQL
- Python
- Git & GitHub
- WSL / Ubuntu

---

## Data

The project uses four CSV files:

- `customers.csv`
- `orders.csv`
- `order_items.csv`
- `products.csv`

The files were loaded into Snowflake as raw tables:

- `CUSTOMERS`
- `ORDERS`
- `ORDER_ITEMS`
- `PRODUCTS`

---

## Snowflake

A Snowflake environment was created to store and process the data.

- Database: `FINANCE_DB`
- Schema: `RAW`
- Warehouse: `FAINACE_WH`

The raw tables were loaded from CSV files and used as the source layer for dbt.

![Snowflake Models](images/snowflake_models.PNG)

---

## dbt Transformations

The raw Snowflake tables were defined as dbt sources and transformed into staging models.

### Staging Models

- `stg_customers`
- `stg_orders`
- `stg_order_items`
- `stg_products`

The staging layer prepares and cleans the raw data before it is used in analytical models.

### Mart Model

A fact model was created:

`fct_daily_order_revenue`

This model combines order and order-item data to calculate order revenue.

---

## dbt Lineage

dbt documentation was generated to visualize the relationships between sources, staging models, and the final fact model.

![dbt Lineage](images/dbt_lineage.PNG)

---

## Data Testing

dbt tests were added to validate data quality.

Tests include:

- `unique` test on `customer_id`
- `accepted_values` test on `order_status`

The tests can be executed using:

```bash
dbt test
```

---

## Airflow Orchestration

Apache Airflow is used to orchestrate and schedule the dbt pipeline.

The DAG contains two tasks:

```text
dbt_run
   ↓
dbt_test
```

The first task builds the dbt models, and the second task runs the data quality tests after the models are successfully created.

![Airflow DAG](images/airflow_dag.PNG)

The pipeline was validated by dropping staging objects from Snowflake and triggering the Airflow DAG. The dbt models were successfully recreated automatically.

---

## dbt Commands

```bash
dbt debug
dbt run
dbt test
dbt docs generate
dbt docs serve
```

---

## What I Learned

Through this project, I gained hands-on experience with:

- Creating Snowflake databases, schemas, warehouses, and tables
- Loading CSV files into Snowflake
- Connecting dbt Core with Snowflake
- Understanding dbt project structure
- Defining dbt sources
- Building staging and mart models
- Using `source()` and `ref()`
- Creating data quality tests
- Generating dbt documentation and lineage
- Building an Apache Airflow DAG
- Scheduling and orchestrating dbt workflows
- Building an end-to-end ELT pipeline

---

## Pipeline Summary

```text
CSV Files
    ↓
Snowflake Raw Tables
    ↓
dbt Sources
    ↓
Staging Models
    ↓
Mart / Fact Model
    ↓
dbt Tests

Airflow → dbt_run → dbt_test
```