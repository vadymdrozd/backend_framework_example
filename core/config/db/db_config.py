import os

from sqlalchemy import create_engine

from dotenv import load_dotenv

load_dotenv()

db_connection_string = (f"mysql+pymysql://"
                        f"{os.getenv('HUM_DB_USER')}:"
                        f"{os.getenv('HUM_DB_PASS')}@"
                        f"{os.getenv('HUM_DB_HOST')}:"
                        f"{os.getenv('HUM_DB_PORT')}/"
                        f"{os.getenv('HUM_DB_NAME')}")

mysql_engine = create_engine(db_connection_string)
