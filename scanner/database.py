import sqlite3
from datetime import datetime

DB_NAME = "netguard.db"


def connect():
    return sqlite3.connect(DB_NAME)


def create_database():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS scans(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        ip TEXT,

        hostname TEXT,

        mac TEXT,

        port INTEGER,

        service TEXT,

        product TEXT,

        version TEXT,

        status TEXT,

        risk TEXT,

        scan_type TEXT,

        scan_date TEXT

    )
    """)

    conn.commit()
    conn.close()


def save_scan(
    ip,
    hostname,
    mac,
    port,
    service,
    product,
    version,
    status,
    risk,
    scan_type
):

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO scans(

        ip,

        hostname,

        mac,

        port,

        service,

        product,

        version,

        status,

        risk,

        scan_type,

        scan_date

    )

    VALUES(?,?,?,?,?,?,?,?,?,?,?)

    """,(

        ip,

        hostname,

        mac,

        port,

        service,

        product,

        version,

        status,

        risk,

        scan_type,

        datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    ))

    conn.commit()

    conn.close()


def get_history():

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""

    SELECT *

    FROM scans

    ORDER BY id DESC

    """)

    data = cursor.fetchall()

    conn.close()

    return data


create_database()