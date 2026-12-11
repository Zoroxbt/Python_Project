import sqlite3
import csv
import io
from datetime import date
import streamlit as st

def connect_db():
    return sqlite3.connect("repair_shop.db")

def create_tables():
    connection = connect_db ()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS repairs(
            repair_id INTEGER PRIMARY KET AUTOINCREMENT,
            cuntomer_name TEXT,
            contact_number TEXT,
            device_type TEXT,
            device_model TEXT,
            problem TEXT,
            services TEXT,
            parts TEXT,
            labor_cost REAL,
            parts_cost REAL,
            status TEXT,
            repair_date TEXT
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXIST payments(
         payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
         repair_id INTEGER,
         amount REAL,
         payment_date TEXT
         
      )
   """ )
    
    connection.commit()
    connection.close()