"""
Glam Hub – Salon & Parlour Management Software Project
Phase 1: Requirement Understanding & KPI Definition
"""

from dataclasses import dataclass


@dataclass
class KPI:
    name: str
    description: str
    formula: str
    business_purpose: str


KPIS = [
    KPI(
        name="Total Bookings",
        description="Total number of appointments booked during a selected period.",
        formula="COUNT(appointment_id)",
        business_purpose="Helps understand demand for salon services."
    ),
    KPI(
        name="Completed Appointment Rate",
        description="Percentage of appointments successfully completed.",
        formula="Completed Appointments / Total Bookings * 100",
        business_purpose="Measures service fulfillment and operational efficiency."
    ),
    KPI(
        name="Total Revenue",
        description="Total billing amount generated from completed services.",
        formula="SUM(final_amount)",
        business_purpose="Tracks salon income and monthly performance."
    ),
    KPI(
        name="Customer Retention Rate",
        description="Percentage of customers who returned for another service.",
        formula="Returning Customers / Total Customers * 100",
        business_purpose="Shows customer loyalty and repeat business."
    ),
    KPI(
        name="Inventory Usage",
        description="Tracks product consumption during salon services.",
        formula="SUM(quantity_used)",
        business_purpose="Supports product stock planning and cost control."
    ),
]


def display_kpis() -> None:
    """Print all KPI definitions in a readable format."""
    for kpi in KPIS:
        print(f"\nKPI: {kpi.name}")
        print(f"Description: {kpi.description}")
        print(f"Formula: {kpi.formula}")
        print(f"Business Purpose: {kpi.business_purpose}")


if __name__ == "__main__":
    display_kpis()
