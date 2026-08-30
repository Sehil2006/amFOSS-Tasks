import sqlite3
dbname = "ecnomy.db"

def init_db():
    with sqlite3.connect(dbname) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """create table if not exists users (user_id INTEGER PRIMARY KEY,username TEXT,balance INTEGER DEFAULT 100,last_daily INTEGER DEFAULT 0,last_rob INTEGER DEFAULT 0)"""
        )
        conn.commit()

def get_user(user_id: int, username: str):
    with sqlite3.connect(dbname) as conn:
        cursor = conn.cursor()
        cursor.execute("select* from users Where user_id = ?",(user_id,))
        user =cursor.fetchone()
        if user == None:
            cursor.execute("insert into users (user_id, username,balance , last_daily, last_rob) values (?,?,?,?,?)" ,(user_id,username,100,0,0))
            conn.commit()
            cursor.execute("select * from Where user_id = ?", (user_id,))
            user = cursor.fetchone()

        return user
def update_balance(user_id: int,amont: int):
    with sqlite3.connect(dbname) as conn:
        cursor = conn.cursor()
        cursor.execute("update users set balance=balance+? where user_id = ? ",(amont,user_id))
        conn.commit()

def update_times(user_id: int,coloum_name: str,time: int):
    with sqlite3.connect(dbname) as conn:
        cursor = conn.cursor()
        cursor.execute(f"Update users set {coloum_name}=? where user_id = ?" ,(time, user_id))
        conn.commit
        
def topuser(limit: int = 5):
    with sqlite3.connect(dbname) as conn:
        cursor = conn.cursor()
        cursor.execute("select username , balance from users order by balance desc limit ? ",(limit,))
        return cursor.fetchall()