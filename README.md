# Metadata Service (FastAPI + PostgreSQL)

## How to Run

docker-compose up --build

## API will be available at:

http://localhost:8000

## Docsc:

http://localhost:8000/docs

## Architecture

- FastAPI for REST APIs
- PostgreSQL for metadata storage
- SQLAlchemy ORM
- Alembic for migrations
- Dataset FQN as primary key
- Lineage stored as directed edges
- Cycle detection using DFS
- Search priority based ordering

## Features

- Add dataset metadata
- Define lineage (with cycle prevention)
- Search datasets by name, column, schema, database

## datasets with endpoints

## POST /datasets/

{
  "fqn": "snowflake_prod.sales.public.orders",
  "columns": {
    "order_id": "int",
    "customer_id": "int",
    "order_date": "date"
  }
}
<!-- ------------ -->

{
  "fqn": "snowflake_prod.sales.public.orders_clean",
  "columns": {
    "order_id": "int",
    "total_amount": "float"
  }
}
<!-- ------------ -->

## POST /datasets/lineage

{
  "upstream": "snowflake_prod.sales.public.orders",
  "downstream": "snowflake_prod.sales.public.orders_clean"
}

## GET /datasets/search?q=order

Response :

[
  [1, "snowflake_prod.sales.public.orders"],
  [2, "snowflake_prod.sales.public.orders_clean"]
]