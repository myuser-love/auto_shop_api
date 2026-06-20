import pymysql
from config.config import DB_HOST, DB_USER, DB_PWD, DB_NAME


class DBUtil:
    def __init__(self):
        self.conn=pymysql.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PWD,
            name=DB_NAME,
            charset="utf8mb4"
        )
        self.cursor = self.conn.cursor(cursor=pymysql.cursors.DictCursor)
    def query_one(self,sql):
        self.cursor.execute(sql)
        return self.cursor.fetchone()
    def query_all(self,sql):
        self.cursor.execute(sql)
        return self.cursor.fetchall()
    def execute_sql(self,sql):
        self.cursor.execute(sql)
        self.conn.commit()
    def close(self):
        self.cursor.close()
        self.conn.close()
        
