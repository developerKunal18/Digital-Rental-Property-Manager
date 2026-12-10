import csv
from datetime import date
from pathlib import Path

from storage import load_data, save_data
from validators import (
    validate_text,
    validate_amount,
    validate_date,
    validate_month,
    validate_status
)


BASE_DIR = Path(__file__).resolve().parent
EXPORT_DIR = BASE_DIR / "exports"


class RentalPropertyManager:

    def __init__(self):
        self.data = load_data()

    def save(self):
        save_data(self.data)

    @staticmethod
    def generate_id(records, prefix):
        numbers = []

        for record in records:
            record_id = record.get("id", "")

            if record_id.startswith(prefix):
                try:
                    numbers.append(int(record_id[len(prefix):]))
                except ValueError:
                    continue

        return f"{prefix}{max(numbers, default=0) + 1:03d}"

    def find_property(self, property_id):
        return next(
            (
                item for item in self.data["properties"]
                if item["id"] == property_id
            ),
            None
        )

    def find_tenant(self, tenant_id):
        return next(
            (
                item for item in self.data["tenants"]
                if item["id"] == tenant_id
            ),
            None
        )

    def add_property(self, name, address, property_type):
        name = validate_text(name, "Property name")
        address = validate_text(address, "Address")
        property_type = validate_text(
            property_type, "Property type"
        )

        property_item = {
            "id": self.generate_id(
                self.data["properties"], "PROP"
            ),
            "name": name,
            "address": address,
            "property_type": property_type,
            "created_at": date.today().isoformat()
        }

        self.data["properties"].append(property_item)
        self.save()

        return property_item

    def list_properties(self):
        return self.data["properties"]

    def add_tenant(
        self,
        name,
        phone,
        property_id,
        monthly_rent,
        lease_start,
        lease_end
    ):
        name = validate_text(name, "Tenant name")
        phone = validate_text(phone, "Phone number")

        property_item = self.find_property(property_id)

        if not property_item:
            raise ValueError("Property not found.")

        monthly_rent = validate_amount(
            monthly_rent, "Monthly rent"
        )

        lease_start = validate_date(
            lease_start, "Lease start date"
        )

        lease_end = validate_date(
            lease_end, "Lease end date"
        )

        if lease_end < lease_start:
            raise ValueError(
                "Lease end date cannot be before lease start date."
            )

        for tenant in self.data["tenants"]:
            if (
                tenant["property_id"] == property_id
                and tenant["status"] == "Active"
            ):
                raise ValueError(
                    "This property already has an active tenant."
                )

        tenant = {
            "id": self.generate_id(
                self.data["tenants"], "TEN"
            ),
            "name": name,
            "phone": phone,
            "property_id": property_id,
            "monthly_rent": monthly_rent,
            "lease_start": lease_start,
            "lease_end": lease_end,
            "status": "Active",
            "created_at": date.today().isoformat()
        }

        self.data["tenants"].append(tenant)
        self.save()

        return tenant

    def list_tenants(self):
        return self.data["tenants"]

    def search_tenants(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return []

        return [
            tenant
            for tenant in self.data["tenants"]
            if keyword in tenant["name"].lower()
            or keyword in tenant["phone"].lower()
            or keyword in tenant["id"].lower()
        ]

    def update_tenant_status(self, tenant_id, status):
        tenant = self.find_tenant(tenant_id)

        if not tenant:
            raise ValueError("Tenant not found.")

        status = validate_status(status)

        if status == "Active":
            for other in self.data["tenants"]:
                if (
                    other["property_id"] == tenant["property_id"]
                    and other["id"] != tenant_id
                    and other["status"] == "Active"
                ):
                    raise ValueError(
                        "Another active tenant already occupies this property."
                    )

        tenant["status"] = status
        self.save()

        return tenant

    def record_payment(
        self,
        tenant_id,
        month,
        payment_date,
        amount
    ):
        tenant = self.find_tenant(tenant_id)

        if not tenant:
            raise ValueError("Tenant not found.")

        month = validate_month(month)
        payment_date = validate_date(
            payment_date, "Payment date"
        )
        amount = validate_amount(amount, "Payment amount")

        if tenant["status"] != "Active":
            raise ValueError(
                "Payments can only be recorded for active tenants."
            )

        if not (
            tenant["lease_start"][:7] <= month
            <= tenant["lease_end"][:7]
        ):
            raise ValueError(
                "Selected month is outside the tenant's lease period."
            )

        existing = next(
            (
                payment for payment in self.data["payments"]
                if payment["tenant_id"] == tenant_id
                and payment["month"] == month
            ),
            None
        )

        if existing:
            if existing["status"] == "Paid":
                raise ValueError(
                    "Payment for this month is already recorded."
                )

            existing["amount"] = amount
            existing["payment_date"] = payment_date
            existing["status"] = "Paid"

            self.save()
            return existing

        payment = {
            "id": self.generate_id(
                self.data["payments"], "PAY"
            ),
            "tenant_id": tenant_id,
            "month": month,
            "amount": amount,
            "payment_date": payment_date,
            "status": "Paid"
        }

        self.data["payments"].append(payment)
        self.save()

        return payment

    def get_monthly_status(self, month):
        month = validate_month(month)
        records = []

        for tenant in self.data["tenants"]:
            if tenant["status"] != "Active":
                continue

            if not (
                tenant["lease_start"][:7] <= month
                <= tenant["lease_end"][:7]
            ):
                continue

            payment = next(
                (
                    item for item in self.data["payments"]
                    if item["tenant_id"] == tenant["id"]
                    and item["month"] == month
                ),
                None
            )

            property_item = self.find_property(
                tenant["property_id"]
            )

            records.append({
                "tenant_id": tenant["id"],
                "tenant_name": tenant["name"],
                "property_name": (
                    property_item["name"] if property_item else "Unknown"
                ),
                "monthly_rent": tenant["monthly_rent"],
                "paid_amount": (
                    payment["amount"] if payment else 0
                ),
                "status": "Paid" if payment else "Pending",
                "payment_date": (
                    payment["payment_date"] if payment else "-"
                )
            })

        return records

    def tenant_payment_history(self, tenant_id):
        if not self.find_tenant(tenant_id):
            raise ValueError("Tenant not found.")

        return sorted(
            [
                payment
                for payment in self.data["payments"]
                if payment["tenant_id"] == tenant_id
            ],
            key=lambda item: item["month"],
            reverse=True
        )

    def monthly_report(self, month):
        records = self.get_monthly_status(month)

        total_rent = sum(
            item["monthly_rent"] for item in records
        )

        total_collected = sum(
            item["paid_amount"] for item in records
        )

        total_pending = sum(
            item["monthly_rent"] - item["paid_amount"]
            for item in records
        )

        return {
            "month": month,
            "records": records,
            "total_tenants": len(records),
            "total_rent": round(total_rent, 2),
            "total_collected": round(total_collected, 2),
            "total_pending": round(total_pending, 2)
        }

    def export_payments(self):
        EXPORT_DIR.mkdir(exist_ok=True)

        file_path = EXPORT_DIR / "rental_payments.csv"

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Payment ID",
                "Tenant ID",
                "Tenant Name",
                "Month",
                "Amount",
                "Payment Date",
                "Status"
            ])

            for payment in self.data["payments"]:
                tenant = self.find_tenant(
                    payment["tenant_id"]
                )

                writer.writerow([
                    payment["id"],
                    payment["tenant_id"],
                    tenant["name"] if tenant else "Unknown",
                    payment["month"],
                    payment["amount"],
                    payment["payment_date"],
                    payment["status"]
                ])

        return file_path
