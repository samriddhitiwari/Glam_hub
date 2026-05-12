"""
Glam Hub – Salon & Parlour Management Software Project
Phase 1 / Week 2: Data Planning
"""

import pandas as pd
from pathlib import Path


OUTPUT_DIR = Path("data_templates")
OUTPUT_DIR.mkdir(exist_ok=True)


templates = {
    "customers.csv": [
        "customer_id",
        "customer_name",
        "phone_number",
        "email",
        "gender",
        "registration_date",
        "customer_type"
    ],
    "appointments.csv": [
        "appointment_id",
        "customer_id",
        "appointment_date",
        "service_id",
        "staff_id",
        "appointment_status",
        "booking_channel"
    ],
    "billing.csv": [
        "bill_id",
        "appointment_id",
        "customer_id",
        "service_amount",
        "discount_amount",
        "tax_amount",
        "final_amount",
        "payment_mode",
        "billing_date"
    ],
    "products_inventory.csv": [
        "product_id",
        "product_name",
        "category",
        "opening_stock",
        "quantity_used",
        "closing_stock",
        "reorder_level"
    ],
}


def create_templates() -> None:
    """Create empty CSV templates with required columns."""
    for file_name, columns in templates.items():
        df = pd.DataFrame(columns=columns)
        file_path = OUTPUT_DIR / file_name
        df.to_csv(file_path, index=False)
        print(f"Created template: {file_path}")


if __name__ == "__main__":
    create_templates()
