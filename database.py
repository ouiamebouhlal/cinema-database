import hashlib
from contextlib import closing

import psycopg2
import streamlit as st


def connect():
    db = st.secrets["connections"]["postgresql"]
    return psycopg2.connect(host=db["host"], database=db["database"],
                            user=db["username"], password=db["password"],
                            port=db["port"])


def read(sql, params=()):
    with closing(connect()) as conn, conn.cursor() as cur:
        cur.execute(sql, params)
        return cur.fetchall()


def execute(sql, params=()):
    with closing(connect()) as conn, conn:   # commit, or rollback if error
        with conn.cursor() as cur:
            cur.execute(sql, params)


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
import hashlib
from contextlib import closing

import pandas as pd
import psycopg2
import streamlit as st


def connect():
    db = st.secrets["connections"]["postgresql"]
    return psycopg2.connect(host=db["host"], database=db["database"],
                            user=db["username"], password=db["password"],
                            port=db["port"])


def read(sql, params=()):
    with closing(connect()) as conn, conn.cursor() as cur:
        cur.execute(sql, params)
        return cur.fetchall()


def table(sql, params=()):
    """Same as read() but returns a table with column names (for st.dataframe)."""
    with closing(connect()) as conn, conn.cursor() as cur:
        cur.execute(sql, params)
        return pd.DataFrame(cur.fetchall(), columns=[c[0] for c in cur.description])


def execute(sql, params=()):
    with closing(connect()) as conn, conn:   # commit, or rollback if error
        with conn.cursor() as cur:
            cur.execute(sql, params)


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()