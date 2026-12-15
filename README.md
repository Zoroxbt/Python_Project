**Computer Repair Shop Transaction Management System**
**Project Description**

The Computer Repair Shop Transaction Management System is a web-based application developed using Python and Streamlit. It helps computer repair shops manage customer information, repair transactions, device details, and payments.
The system uses SQLite to store repair and payment records in a local database.

**Features**

* Displays the total repairs, active repairs, completed repairs, and payments received.

* Records customer information, device details, reported problems, services, parts, and costs.

* Allows staff to search repair records, view repair details, and update repair status.

*  Records initial and additional payments and calculates the remaining balance.

* Displays repair transactions and payment records within a selected date range.

* Allows users to download repair and payment reports as CSV files

**Technologies Used**

* Python
* Streamlit
* SQLite
* CSV


**Installation** **and** **Setup** 
1. Install Python on your computer.
2. Install Streamlit by running:
3. pip install streamlit
4. Download or clone this repository.
5. Open the project folder in VS Code or Command Prompt.
6. Run the application using:
7. streamlit run app.py
8. Open the local URL provided by Streamlit in your web browser.
 
**Database**

The system uses SQLite to store repair transactions and payment records. The database file is named repair_shop.db and is created automatically when the application runs.

**Limitations**

* Does not automatically diagnose computer problems.  
* Does not process online payments through banks, cards, or e-wallets.
* Does not include user login or role-based access.
* Does not support remote access from multiple computers.
* Does not manage parts inventory or stock levels.
* Does not include automatic cloud backup.

**Project Purpose**

This project aims to make computer repair shop transactions more organized by reducing manual recordkeeping and making repair information and payment records easier to manage.Developers
Developed by Group 2 as a project for IT Elective 2 (IT5/L).
