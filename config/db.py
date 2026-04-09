from sqlalchemy import MetaData, create_engine

meta = MetaData()
engine = create_engine("mysql+pymysql://phpmyadmin:Cinqpourcent!@localhost:3306/deidob")

conn = engine.connect()
