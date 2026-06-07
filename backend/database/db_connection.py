import sqlite3

DATABASE_PATH = "database/project_analytics.db"

def get_connection():

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    return connection