from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app import models, schemas
from app.utils import detect_cycle

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def add_dataset(data: schemas.DatasetCreate, db: Session = Depends(get_db)):
    if db.query(models.Dataset).get(data.fqn):
        raise HTTPException(status_code=400, detail="Dataset already exists")

    parts = data.fqn.split(".")
    if len(parts) != 4:
        raise HTTPException(
            status_code=400,
            detail="FQN must be in format: connection.database.schema.table"
        )

    ds = models.Dataset(
        fqn=data.fqn,
        connection=parts[0],
        database=parts[1],
        schema=parts[2],
        table=parts[3],
        columns=data.columns
    )

    db.add(ds)
    db.commit()

    return {"message": "Dataset added successfully"}

@router.post("/lineage")
def add_lineage(data: schemas.LineageCreate, db: Session = Depends(get_db)):
    graph = {}

    for l in db.query(models.Lineage).all():
        graph.setdefault(l.upstream, []).append(l.downstream)

    if detect_cycle(graph, data.downstream, data.upstream):
        raise HTTPException(
            status_code=400,
            detail="Cycle detected in lineage"
        )

    lineage = models.Lineage(
        upstream=data.upstream,
        downstream=data.downstream
    )

    db.add(lineage)
    db.commit()
    db.refresh(lineage)

    return {"message": "Lineage created successfully"}

@router.get("/search")
def search(q: str, db: Session = Depends(get_db)):
    results = []
    query = q.lower()

    datasets = db.query(models.Dataset).all()

    for d in datasets:
        score = 0

        table = d.table.lower()
        schema = d.schema.lower()
        database = d.database.lower()
        columns = [c.lower() for c in d.columns.keys()]

        if table == query or table == query + "s" or query == table + "s":
           score = 1                      

        elif table.startswith(query):
            score = 2                      

        elif query in table:
            score = 3                      
        elif query in columns:
            score = 4                     

        elif any(query in col for col in columns):
            score = 5                       
        if score:
            results.append((score, d.fqn))

    results.sort(key=lambda x: x[0])
    return results