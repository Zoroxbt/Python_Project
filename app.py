import sqlite3
import csv
import io
from datetime import date

import streamlit as st

st.set_page_config(
    page_title="Computer Repair Shop",
    page_icon="🛠️",
    layout="wide"
)

st.markdown("""
<style>
    .stApp {
        background-color: #111827;
        color: #F9FAFB;
        font-size: 19px;
    }

    .main .block-container {
        max-width: 1500px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
        padding-left: 3rem;
        padding-right: 3rem;
    }

    h1 {
        font-size: 42px !important;
        ling-height: 1.2 !important;
        margin-bottom: 0.7rem !important;
    }

    h2 {
        font-size: 32px !important;
    }

    h3 {
        font-size: 25px !important;
    }

    p, label, stMarkdown, .stCaption {
        font-size: 19px;
    }

    [data-testid="stCaptionContainer"] p{
        font-size: 17px !important;
    }

    [data-testid="stSidebar"] {
        background-color: #1F2937;
        min-width: 350px;
        max-width: 350px;
    }

    [data-testid="stSidebar"] > div {
        padding: 2.2rem 1.5rem;
    }

    [data-testid="stSidebar"] * {
        color: #F9FAFB;
        font-size: 19px;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        font-size: 30px !important;
        line-height: 1.3;
    }

    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] [role="radiogroup"] p {
        font-size: 19px !important;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label {
        padding: 9px 0;
        margin-bottom: 7px;
    }

    [data-testid="stMetric"] {
        background-color: #273449;
        padding: 25px;
        border-radius: 14px;
        border: 1px solid #6D4BC3;
        min-height: 135px;
    }

    [data-testid="stMetricLabel"] {
        font-size: 18px !important;
    }

    [data-testid="stMetricValue"] {
        font-size: 32px !important;
    }

    .stButton > button,
    .stFormSubmitButton > button,
    .stDownloadButton > button {
        background-color: #8B5CF6;
        color: white;
        border: 0;
        border-radius: 10px;
        padding: 0.85rem 1.25rem;
        min-height: 52px;
        font-size: 18px;
        font-weight: 600;
    }

    .stButton > button:hover,
    .stFormSubmitButton > button:hover,
    .stDownloadButton > button:hover {
        background-color: #7C3AED;
        color: white;
        border: 5;
    }

    [data-testid="stTextInput"] input,
    [data-testid="stTextArea"]textarea,
    [data-testid="stNumberInput"] input,
    [data-testid="stDateInput"] input{
        background-color #273449;
        color: #F9FAFB;
        border-radius: 9px;
        min-height: 48px;
        font-size  18px;
        padding: 0.65rem 0.8rem;
    }

    [data-testid="stTextArea"] textarea{
        min-height: 120px;    
    }

    [data-testid="stSelectBox"] > div > div {
        background-color: #273449;
        min-height: 48px;
        font-size 18px;
    }

    [data-testid="stAlert"] {
        border-radius: 12px;
        padding: 1.1re, 1.2rem;
        margin-buttom: 1.5rem;
    }
    [data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 12px
    }

    hr{
        border-color: #374151
        margin-top: 1.5rem;
        margin-buttom: 1.5rem;
    }

    @media (max-width: 900px) {
        .main .block-container{
            padding-left: 1.2rem;
            padding-right: 1.2rem;
        }   

        h1 {
            font-size: 34px !important;
        }
        h2 {
            font-size 27px !important;
        }
    }
</style>
""", unsafe_allow_html=True)


def connect_db():
    return sqlite3.connect("repair_shop.db")

def create_tables():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS repairs (
            repair_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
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
        CREATE TABLE IF NOT EXISTS payments (
            payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            repair_id INTEGER,
            amount REAL,
            payment_date TEXT
        )
    """)
    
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
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute ("""
        INSERT INTO repairs (
            customer_name, contact_number, device_type, device_model,
            problem, services, parts, labor_cost, parts_cost, status, repair_date
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        customer, contact, device, model, problem, services, parts,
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
    connection = connect_db()
    cursor = connection.cursor()
    
    cursor.execute(
        "UPDATE repairs SET status = ? WHERE repair_id = ?",
        (status, repair_id)
    )
    
    connection.commit()
    connection.close()
    
    
def get_payments_between(start_date, end_date):
    connection = connect_db()
    cursor = connection.cursor()
    
    cursor.execute("""
        SELECT payment_id, repair_id, amount, payment_date
        FROM payments
        WHERE payment_date BETWEEN ? AND ?
        ORDER BY payment_date
    """, (str(start_date), str(end_date)))
    
    records = cursor.fetchall()
    connection.close()
    return records
    
    
def get_repairs_between(start_date, end_date):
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


create_tables()


st.title("Computer Repair Shop Transaction Management System")
st.write("A simple system for recording repairs and payments.")

page = st.sidebar.selectbox(
    "Choose a Page",
    ["Dashboard", "New Repair", "Manage Repairs", "Reports"]
)


if page == "Dashboard":
    st.header("Dashboard")

    repairs = get_repairs()

    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("Select SUM(amount) FROM payments")
    total_payments = cursor.fetchone()[0]
    connection.close()

    if total_payments is None:
        total_payments = 0

    total_repairs = len(repairs)
    completed = 0
    released = 0

    for repair in repairs:
        if repair[10] == "Completed":
            completed = completed + 1
        elif repair[10] == "Released":
            released = released + 1

    active = total_repairs - completed - released 

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Repairs", total_repairs)
    col2.metric("Active Repairs", active)
    col3.metric("Completed", completed)
    col4.metric("Payments Received", "₱{:,.2f}".format(total_payments))

    st.subheader("Recent Repairs")

    if len(repairs) == 0:
        st.info("There are no repair records yet.")
    else:
        for repair in repairs[:5]:
            st.write(
                "Repair #", repair[0],
                "| Customer:", repair[1],
                "| Device:", repair[3],
                "| Status:", repair[10]
            )


elif page == "New Repair":
    st.header("Add a New Repair")

    with st.form("repair_form"):
        st.subheader("Customer Information")
        customer = st.text_input("Customer Name")
        contact = st.text_input("Contact Number")

        st.subheader("Device Information")
        device = st.text_input("Device Type")
        model = st.text_input("Device Model")

        st.subheader("Repair Information")
        problem = st.text_area("Reported Problem")
        services = st.text_area("Services to be Done")
        parts = st.text_area("Parts Descriptions")

        st.subheader("Costs and Payment")
        labor = st.number_input("Labor Cost", min_value=0.0, step=50.0)
        parts_cost = st.number_input("Parts Cost", min_value=0.0, step=50.0)
        first_payment = st.number_input(
            "Inital Payment", min_value=0.0, step=50.0
        )

        total = labor + parts_cost
        balance = total - first_payment

        st.write("Total Cost: ₱{:,.2f}".format(total))
        st.write("Balance: ₱{:,.2f}".format(balance))

        save_button = st.form_submit_button("Save Repair")

    if save_button:
        if customer == "" or device == "" or problem == "":
                st.error("Please enter the customer name, device type, and problem.")
        elif first_payment > total:
                st.error("The initial payment cannot be higher than the total cost.")
        else:
                save_repair(
                    customer, contact, device, model, problem, services,
                    parts, labor, parts_cost, first_payment
                )
                st.success("Repair record saved!") 


elif page == "Manage Repairs":
    st.header ("Manage Repairs Records")

    repairs = get_repairs()

    if len(repairs) == 0:
        st.info("There are no repair records yet.")
    else:
        search = st.text_input("Search customer name or repair ID")

        for repair in repairs:
            if search == "" or search.lower() in repair[1].lower() or search in str(repair[0]):
                st.write(
                    "Repair #", repair[0],
                    "| Customer:", repair[1],
                    "| Device:", repair[3],
                    "| Status:", repair[10],
                )

        repair_options = []
        for repair in repairs:
            repair_options.append(
                str(repair[0]) + " - " + repair[1] + " - " + repair[3]
            )

        chosen_repair = st.selectbox("Select a Repair", repair_options)
        chosen_index = repair_options.index(chosen_repair)
        selected = repairs[chosen_index]

        repair_id = selected[0]
        total_cost = selected[8] + selected[9]
        paid = get_total_paid(repair_id)
        balance = total_cost - paid

        st.subheader("Repair Details")
        st.write("Customer:", selected[1])
        st.write("Contact Number:", selected[2])
        st.write("Device:", selected[3])
        st.write("Model:", selected[4])
        st.write("Reported Problem:", selected[5])
        st.write("Services:", selected[6])
        st.write("Parts:", selected[7])
        st.write("Total Cost: ₱{:,.2f})".format(total_cost))
        st.write("Amount Paid: ₱{:,.2f})".format(paid))
        st.write("Remaining Balance: ₱{:,.2f}".format(balance))

        st.subheader("Change Repair Status")
        status_list = [
            "Received", "Diagnosing", "In Repair", 
            "Waiting for Parts", "Completed", "Released"
        ]

        new_status = st.selectbox(
            "New Status",
            status_list,
            index=status_list.index(selected[10])
        )

        if st.button("Update Status"):
            change_status(repair_id, new_status)
            st.success("Repair status updated.")
            st.rerun()

        st.subheader("Add a Payment")
        new_payment = st.number_input(
            "Payment Amount",
            min_value=0.0,
            step=50.0,
            key="new_payment"
            )
        
        if st.button("Save Payment"):
            if new_payment <= 0:
                st.error("Enter an amount greater than zero.")
            elif new_payment > balance:
                st.error("Payment cannot be higher than the remaining balance.")
            else:
                add_payment(repair_id, new_payment)
                st.success("Payment saved.")
                st.rerun()
                

elif page == "Reports":
    st.header("Reports")

    start_date = st.date_input (
        "Start Date",
        value=date.today().replace(day=1)
    )
    end_date = st.date_input("End Date", value=date.today())

    if start_date > end_date:
        st.error("Start date must not be later than end date.")
    else:
        repair_report = get_repairs_between(start_date, end_date)
        payment_report = get_payments_between(start_date, end_date)

        st.subheader("Repair Transactions")

        if len(repair_report) == 0:
            st.info("No repair transactions found for these dates.")
        else:
            st.write("Number of repairs:", len(repair_report))
            for repair in repair_report:
                st.write(
                    "Repair #", repair[0],
                    "| Customer:", repair[1],
                    "| Device:", repair[3],
                    "| Status:", repair[10],
                    "| Date:", repair[11],
                )

        st.subheader("Payments")

        total_income = 0
        for payment in payment_report:
            total_income = total_income + payment [2]
            st.write(
                "Payment #", payment[0],
                "Repair #", payment[1],
                "Amount: ₱{:,.2f}".format (payment[2]),
                "DATE:", payment[3]
            )
            
        st.metric("Payment Received", "₱{:,.2f}".format(total_income))
        
        repair_text = io.StringIO()
        repair_writer = csv.writer(repair_text)
        repair_writer.writerow([
            "Repair ID", "Customer", "Contact", "Device", "Model",
            "Problem", "Services", "Parts", "Labor Cost", "Parts Cost",
            "Status", "Repair Date"
        ])
        for repair in repair_report:
            repair_writer.writerow(repair)
        
        st.download_button(
            "Download Repair Report",
            repair_text.getvalue(),
            "repair_report.csv",
            "text/csv"
        )
    
        payment_text = io.StringIO()
        payment_writer = csv.writer(payment_text)
        payment_writer.writerow([
            "Payment ID", "Repair ID", "Amount", "Payment Date"
        ])
        for payment in payment_report:
            payment_writer.writerow(payment)

        st.download_button(
            "Download payment report",
            payment_text.getvalue(),
            "payement_report.csv",
            "text/csv"
        )