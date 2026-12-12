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
            repair_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            contact_number TEXT,
            device_type TEXT,
            device_model TEXT,s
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
        CREATE TABLE IF NOT EXISTS payments(
         payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
         repair_id INTEGER,
         amount REAL,
         payment_date TEXT
         
      )
   """ )
    
    connection.commit()
    connection.close()

def get_repairs():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM repairs ORDER BY repair_id DESC")
        
    records = cursor.fetchall()
    connection.close()
        
    return records


def get_total_paid(repair_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT SUM(amount) FROM payments WHERE repair_id =?",
    (repair_id,)
    )
    
    result = cursor.fetchone()[0]
    connection.close()
    
    if result is None:
        return 0
    
    return result

def add_payment(repair_id, amount):
    connection = connect_db()
    cursor = connection.cursor()
    
    cursor.execute(
        "INSERT INTO payments (repair_id, amount, payment_date) VALUES (?, ?, ?)",
        (repair_id, amount, str(date.today()))
    )
    
    connection.commit()
    connection.close()

def save_repair(customer, contact, device, model, problem, services,
                parts, labor, parts_cost, first_payment):
    connection = connection_db()
    cursor = connection.cursor()

    cursor.execute ( """
        INSERT INTO repair
            customer_name, contact_number, device_type, device_model,
            problem, services, parts, labor_cost, part_cost, status, repair_date
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        customer, contact, device, model, model, problem, services, parts,
        labor, parts_cost, "Received", str(date.today())
    ))


    repair_id = cursor.lastrowid

    if first_payment > 0:
        cursor.execute(
            "INSERT INTO payments (repair_id, amount, payment_date) VALUES (?, ?, ?)",
            (repair_id, first_payment, str(date.today()))
        )

    connection.commit()
    connection.close()

def change_status(repair_id, status):
    connection = connection.db()
    cursor = connection.cursor()
    
    cursor.execute(
        "UPDATE repairs SET status = ? WHERE repair_id = ?",
        (status, repair_id)
    )
    
    connection.commit()
    connection.close()
    
def get_payments_between(start_date, end_date):
    connection = connection.db()
    cursor = connection.cursor()
    
    cursot.execute("""
        SELECT payment_id, repair_id, amount. payment_date
        FROM payments
        WHERE payment_date BETWEEN ? AND ?
        ORDER BY payment_date
    """, (str(start_date), str(end_date)))
    
    records = cursor.fetchall()
    connection.close()
    return records
    
    def get_repairs_between(start_date, enddate):
        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute("""
        SELECT *  FROM repairs
        WHERE repair_date BETWEEN ? AND ?
        ORDER BY repair_date
        """, (str(start_date), str(end_date)))

        records = cursor.fetchall()
        connection.close()
        return records 