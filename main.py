from datetime import date

from property_manager import RentalPropertyManager


manager = RentalPropertyManager()


def separator():
    print("=" * 65)


def show_menu():
    separator()
    print("       DIGITAL RENTAL PROPERTY MANAGER")
    separator()

    print("1. Add Property")
    print("2. View Properties")
    print("3. Register Tenant")
    print("4. View Tenants")
    print("5. Search Tenants")
    print("6. Update Tenant Status")
    print("7. Record Rent Payment")
    print("8. View Monthly Rent Status")
    print("9. Tenant Payment History")
    print("10. Monthly Rent Report")
    print("11. Export Payments to CSV")
    print("0. Exit")

    separator()


def add_property():
    print("\nADD PROPERTY")

    name = input("Property Name: ")
    address = input("Property Address: ")
    property_type = input("Property Type (Flat/Shop/House): ")

    item = manager.add_property(
        name, address, property_type
    )

    print("Property added successfully!")
    print("Property ID:", item["id"])


def view_properties():
    properties = manager.list_properties()

    if not properties:
        print("No properties registered.")
        return

    print("\nREGISTERED PROPERTIES")

    for item in properties:
        print(f"""
ID       : {item['id']}
Name     : {item['name']}
Address  : {item['address']}
Type     : {item['property_type']}
Created  : {item['created_at']}
""")
        separator()


def register_tenant():
    print("\nREGISTER TENANT")

    if not manager.list_properties():
        print("Please add a property first.")
        return

    view_properties()

    name = input("Tenant Name: ")
    phone = input("Phone Number: ")
    property_id = input("Property ID: ")
    rent = input("Monthly Rent (₹): ")
    start = input("Lease Start (YYYY-MM-DD): ")
    end = input("Lease End (YYYY-MM-DD): ")

    tenant = manager.add_tenant(
        name,
        phone,
        property_id,
        rent,
        start,
        end
    )

    print("Tenant registered successfully!")
    print("Tenant ID:", tenant["id"])


def view_tenants():
    tenants = manager.list_tenants()

    if not tenants:
        print("No tenants registered.")
        return

    print("\nTENANT RECORDS")

    for tenant in tenants:
        property_item = manager.find_property(
            tenant["property_id"]
        )

        property_name = (
            property_item["name"] if property_item else "Unknown"
        )

        print(f"""
Tenant ID    : {tenant['id']}
Name         : {tenant['name']}
Phone        : {tenant['phone']}
Property     : {property_name}
Monthly Rent : ₹{tenant['monthly_rent']:.2f}
Lease Start  : {tenant['lease_start']}
Lease End    : {tenant['lease_end']}
Status       : {tenant['status']}
""")
        separator()


def search_tenants():
    keyword = input("Enter tenant name, phone or ID: ")

    results = manager.search_tenants(keyword)

    if not results:
        print("No matching tenants found.")
        return

    for tenant in results:
        print(
            f"{tenant['id']} | {tenant['name']} | "
            f"{tenant['phone']} | {tenant['status']}"
        )


def update_tenant_status():
    tenant_id = input("Tenant ID: ")

    print("Available statuses: Active, Completed")
    status = input("New Status: ")

    tenant = manager.update_tenant_status(
        tenant_id, status
    )

    print(
        f"Tenant {tenant['id']} status updated to "
        f"{tenant['status']}."
    )


def record_payment():
    print("\nRECORD RENT PAYMENT")

    tenant_id = input("Tenant ID: ")

    month = input(
        "Rent Month (YYYY-MM, e.g. 2026-12): "
    )

    payment_date = input(
        f"Payment Date (YYYY-MM-DD, default {date.today()}): "
    ).strip()

    if not payment_date:
        payment_date = date.today().isoformat()

    amount = input("Rent Amount Paid (₹): ")

    payment = manager.record_payment(
        tenant_id,
        month,
        payment_date,
        amount
    )

    print("Rent payment recorded successfully!")
    print("Payment ID:", payment["id"])
    print(f"Amount: ₹{payment['amount']:.2f}")


def monthly_status():
    month = input("Enter Month (YYYY-MM): ")

    records = manager.get_monthly_status(month)

    if not records:
        print("No active tenants found for this month.")
        return

    print(f"\nRENT STATUS FOR {month}")

    for record in records:
        print(f"""
Tenant      : {record['tenant_name']}
Tenant ID   : {record['tenant_id']}
Property    : {record['property_name']}
Rent Due    : ₹{record['monthly_rent']:.2f}
Paid Amount : ₹{record['paid_amount']:.2f}
Status      : {record['status']}
Payment Date: {record['payment_date']}
""")
        separator()


def payment_history():
    tenant_id = input("Enter Tenant ID: ")

    history = manager.tenant_payment_history(tenant_id)

    if not history:
        print("No payment history found.")
        return

    print("\nPAYMENT HISTORY")

    for payment in history:
        print(
            f"{payment['month']} | "
            f"₹{payment['amount']:.2f} | "
            f"{payment['payment_date']} | "
            f"{payment['status']}"
        )


def monthly_report():
    month = input("Enter Month (YYYY-MM): ")

    report = manager.monthly_report(month)

    print(f"\nMONTHLY RENT REPORT - {report['month']}")
    separator()

    print("Total Active Tenants:", report["total_tenants"])
    print(f"Total Rent Due: ₹{report['total_rent']:.2f}")
    print(f"Total Collected: ₹{report['total_collected']:.2f}")
    print(f"Total Pending: ₹{report['total_pending']:.2f}")

    separator()


def export_payments():
    path = manager.export_payments()

    print("Payment records exported successfully!")
    print("File:", path)


def main():
    actions = {
        "1": add_property,
        "2": view_properties,
        "3": register_tenant,
        "4": view_tenants,
        "5": search_tenants,
        "6": update_tenant_status,
        "7": record_payment,
        "8": monthly_status,
        "9": payment_history,
        "10": monthly_report,
        "11": export_payments
    }

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Thank you for using Rental Property Manager!")
            break

        action = actions.get(choice)

        if action:
            try:
                action()
            except (ValueError, RuntimeError) as error:
                print("\nError:", error)
            except OSError as error:
                print("\nFile operation error:", error)
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
