import sqlite3
import os

class DBManager:
    def __init__(self, db_path='data/finance_risk.db'):
        self.db_path = db_path
        # data 폴더가 없으면 생성
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)

    def initialize_db(self, schema_path='src/schema.sql'):
        """SQL 파일을 읽어 테이블 및 뷰 생성"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                with open(schema_path, 'r', encoding='utf-8') as f:
                    sql_script = f.read()
                conn.executescript(sql_script)
                print(f"[SUCCESS] 데이터베이스가 성공적으로 생성되었습니다: {self.db_path}")
        except Exception as e:
            print(f"[ERROR] DB 생성 중 오류 발생: {e}")

if __name__ == "__main__":
    manager = DBManager()
    manager.initialize_db()