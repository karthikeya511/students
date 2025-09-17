from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String
from sqlalchemy.orm import Session

engine = create_engine("sqlite:///mydatabase.db", echo=True)

meta = MetaData()

student_table = Table(
    "student",
    meta,
    Column("id", Integer, primary_key=True),
    Column("Name", String),
    Column("Age", Integer),
    Column("Degree", String)
)

meta.create_all(engine)

def get_session():
    return Session(engine)
