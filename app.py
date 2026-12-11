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

    cursor.execute