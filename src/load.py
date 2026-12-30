import pandas as pd

from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker
from models import Status, DatabaseLoader


base_dir = Path(__file__).resolve().parent.parent

excel = (
    base_dir
    / 'data'
    / 'cleaned_data'
    / 'cleaned_data_likeadream.xlsx'
)

df = pd.read_excel(
    excel,
    sheet_name=None
)


DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="TdJ697/.W1£u",
    host="localhost",
    port=5432,
    database="likeadream_db"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

session = SessionLocal()


try:

    loader = DatabaseLoader()

    loader.load_status(session)
    
    loader.excel_to_sql(
        df,
        session
    )

    print('Succesful Data Migration')

except:
    import traceback
    traceback.print_exc()

finally:

    session.close()