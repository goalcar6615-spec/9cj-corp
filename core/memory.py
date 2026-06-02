import sqlite3
import json
import os
from datetime import datetime

DB_PATH = "data/9cj_memory.db"

def _conn():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect(DB_PATH)

def init_db():
    """สร้างตารางทั้งหมดถ้ายังไม่มี"""
    with _conn() as con:
        con.executescript("""
            CREATE TABLE IF NOT EXISTS messages (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                role      TEXT    NOT NULL,
                content   TEXT    NOT NULL,
                agent     TEXT    DEFAULT 'ceo',
                timestamp TEXT    NOT NULL
            );
            CREATE TABLE IF NOT EXISTS trades (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                direction TEXT,
                entry     REAL,
                sl        REAL,
                tp        REAL,
                lot       REAL,
                status    TEXT    DEFAULT 'PENDING',
                pnl       REAL    DEFAULT 0,
                timestamp TEXT    NOT NULL
            );
            CREATE TABLE IF NOT EXISTS agent_logs (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                agent     TEXT    NOT NULL,
                action    TEXT    NOT NULL,
                result    TEXT,
                timestamp TEXT    NOT NULL
            );
        """)

def save_message(role: str, content: str, agent: str = "ceo"):
    with _conn() as con:
        con.execute(
            "INSERT INTO messages (role, content, agent, timestamp) VALUES (?,?,?,?)",
            (role, content, agent, datetime.now().isoformat())
        )

def get_messages(agent: str = "ceo", limit: int = 20) -> list:
    with _conn() as con:
        rows = con.execute(
            "SELECT role, content, timestamp FROM messages WHERE agent=? ORDER BY id DESC LIMIT ?",
            (agent, limit)
        ).fetchall()
    return [{"role": r[0], "content": r[1], "timestamp": r[2]} for r in reversed(rows)]

def save_trade(direction, entry, sl, tp, lot):
    with _conn() as con:
        cur = con.execute(
            "INSERT INTO trades (direction,entry,sl,tp,lot,timestamp) VALUES (?,?,?,?,?,?)",
            (direction, entry, sl, tp, lot, datetime.now().isoformat())
        )
        return cur.lastrowid

def get_trades(limit: int = 10) -> list:
    with _conn() as con:
        rows = con.execute(
            "SELECT id,direction,entry,sl,tp,lot,status,pnl,timestamp FROM trades ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()
    keys = ["id","direction","entry","sl","tp","lot","status","pnl","timestamp"]
    return [dict(zip(keys, r)) for r in rows]

def log_agent(agent: str, action: str, result: str = ""):
    with _conn() as con:
        con.execute(
            "INSERT INTO agent_logs (agent,action,result,timestamp) VALUES (?,?,?,?)",
            (agent, action, result, datetime.now().isoformat())
        )
