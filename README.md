**Computer Repair Shop Transaction Management System**

**Project Description**

The Computer Repair Shop Transaction Management System is a web-based application developed using Python and Streamlit. It is designed to help computer repair shops organize customer information, repair transactions, device details, and payment records.
The system allows staff to record new repair transactions, view and search saved repair records, update repair statuses, record payments, and generate reports. It uses SQLite as its local database to store repair and payment information.

**Features**
* Displays the total number of repairs, active repairs, completed repairs, and total payments received.
* Allows staff to record customer information, device details, reported problems, services, parts descriptions, labor costs, parts costs, and initial payments.
* Allows staff to search repair records, view repair details, check payment balances, and update repair statuses.
* Records initial and additional payments and calculates the total amount paid and remaining balance.
* Allows staff to update repair progress using the following statuses:
* Received
* Diagnosing
* In Repair
* Waiting for Parts
* Completed
* Released

- **Reports** - Displays repair transactions and payment records based on a selected date range.
- **CSV Download** - Allows staff to download repair and payment reports as CSV files.

**Technologies Used**

* **python** - Used for the system's programming and operations.
* **streamlit** - Used to create the web-based user interface.
* **SQlite** - Used to store repair transactions and payment records in a local database.
* **CSV** - Used to generate downloadable repair and payment reports.

**Requirements**
* Python installed on the computer.
* Streamlit library.
* A web browser.
* Visual Studio Code or Command Prompt (for running the application).

**Installation and Setup**
1. Install Python on your computer.
2. Install Streamlit Open Command Prompt or the terminal and run:
- **pip install streamlit**
4. Download or clone the project repository from GitHub.
5. Open the project folder using Visual Studio Code or Command Prompt.
6. Make sure the main Python file is named app.py.
7. Run the application using:
- **python -m streamlit run app.py**
8. Wait for Streamlit to start and open the local URL provided in the terminal.
9. The system will open in your default web browser.

**Database**

The system uses SQLite to store repair transactions and payment records.
The database file is named repair_shop.db. It is created automatically when the application runs if it does not already exist.

The database contains two main tables:

* repairs - Stores customer information, device details, reported problems, services, parts descriptions, costs, repair status, and repair dates.
* payments - Stores payment IDs, associated repair IDs, payment amounts, and payment dates.

**Limitations**

The current version of the system has the following limitations:

* It does not automatically diagnose computer hardware problems. Staff must enter the reported problems and repair information.
* It does not process online payments through banks, cards, or e-wallets. Payments are recorded manually.
* It does not include user login or role-based access.
* It does not support remote access from multiple computers.
* It does not manage parts inventory, quantities, or stock levels.
* It does not include a dedicated printable receipt.
* It does not provide automatic cloud backup.
* Report accuracy depends on the information entered by staff.

**Project Purpose**

This project aims to make computer repair shop transactions more organized by reducing manual recordkeeping and providing an easier way to manage 
customer information, repair records, payment details, and reports.

**Developers**

Developed by Group 2 as a project for IT Elective 2 (IT5/L).
