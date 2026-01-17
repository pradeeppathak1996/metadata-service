from sqlalchemy import Column, String, ForeignKey, JSON
from app.db import Base

class Dataset(Base):
    __tablename__ = "datasets"
    fqn = Column(String, primary_key=True)
    connection = Column(String)
    database = Column(String)
    schema = Column(String)
    table = Column(String)
    columns = Column(JSON)

class Lineage(Base):
    __tablename__ = "lineage"
    upstream = Column(String, ForeignKey("datasets.fqn"), primary_key=True)
    downstream = Column(String, ForeignKey("datasets.fqn"), primary_key=True)