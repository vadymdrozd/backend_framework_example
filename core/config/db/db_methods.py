from core.config.db.db_config import mysql_engine
from sqlalchemy import text


class DBMethods:

    @staticmethod
    def get_auth_key_by_email(email):
        with mysql_engine.connect() as conn:
            result = conn.execute(text(f"SELECT auth_key FROM `user` WHERE email = '{email}';"))
            return list(result.one())[0]

    @staticmethod
    def get_user_id_by_email(email):
        with mysql_engine.connect() as conn:
            result = conn.execute(text(f"SELECT id FROM `user` WHERE email = '{email}';"))
            return str(list(result.one())[0])

    @staticmethod
    def get_delete_account_token_by_email(email):
        with mysql_engine.connect() as conn:
            result = conn.execute(text(f"SELECT delete_account_token FROM `user` WHERE email = '{email}';"))
            return list(result.one())[0]
