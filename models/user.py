from sqlalchemy import MetaData, Table, Column, create_engine
from sqlalchemy.types import Integer, String
from config.db import meta, conn

engine = create_engine("mysql+pymysql://phpmyadmin:Cinqpourcent!@localhost:3306/deidob")
metadata = MetaData()

users = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String),
    Column("email", String),
    Column("password", String)
)

# === AJOUTEZ CETTE LIGNE ICI ===
metadata.create_all(engine)