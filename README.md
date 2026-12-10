## Digital Rental Property Manager

Project Description

The Digital Rental Property Manager is a Python command-line application designed to help property owners manage rental properties, tenant information, lease periods, and monthly rent payments.

The application stores records using JSON and generates CSV reports for payment tracking.

Features

* Add and view rental properties.
* Register tenants and assign properties.
* Store tenant contact information.
* Maintain monthly rent and lease details.
* Record monthly rent payments.
* Track paid and pending rent.
* Search tenants.
* Update tenant status.
* View tenant payment history.
* Generate monthly rent reports.
* Export payment records to CSV.

Technologies Used

* Python
* JSON
* CSV
* Object-Oriented Programming
* File Handling
* Date Validation

Installation

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/Digital_Rental_Property_Manager.git

2. Open the project folder

cd Digital_Rental_Property_Manager

3. Create a virtual environment (optional)

python -m venv venv

4. Activate the environment

Windows:

venv\Scripts\activate

Linux/macOS:

source venv/bin/activate

5. Run the application

python main.py

No external packages are required.

Application Workflow

1. Add a rental property.
2. Register a tenant for that property.
3. Enter the monthly rent and lease period.
4. Record the tenant’s monthly rent payment.
5. View monthly paid and pending rent.
6. Check the tenant’s payment history.
7. Generate a monthly rent report.
8. Export payment records to CSV.

Example

Property Name: Flat A-101

Tenant Name: Rahul Sharma

Monthly Rent: ₹12,000

Rent Month: 2026-12

Payment Amount: ₹12,000

The application records the payment and marks the tenant’s rent as Paid for December 2026.

Data Storage

All rental records are stored locally in:

data/rental_data.json

CSV reports are generated inside:

exports/

Personal rental records and generated CSV reports are excluded from Git using .gitignore.

Important Notes

* Each property can have only one active tenant at a time.
* A tenant’s lease dates determine the months included in rent tracking.
* This version records one full monthly rent payment per tenant and month.
* The application does not process actual online payments.
* Monthly tracking is based on calendar months.

Future Improvements

* Add a graphical interface using Tkinter.
* Add partial rent payment support.
* Generate rent receipts in PDF format.
* Add lease renewal reminders.
* Add late payment penalties.
* Add MySQL database integration.
* Add tenant login functionality.
* Add dashboard charts.

Learning Outcomes

This project demonstrates:

* Python classes and objects.
* JSON database-style storage.
* CSV report generation.
* CRUD operations.
* Input validation.
* Date handling.
* Searching and filtering.
* Monthly financial calculations.
* Modular Python programming.
