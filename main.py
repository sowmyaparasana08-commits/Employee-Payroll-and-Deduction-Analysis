"""
Employee Payroll and Deduction Analysis
---------------------------------------
Calculates gross salary from basic pay, allowances, overtime, and incentives.
Applies sample provident fund, professional tax, and progressive income tax,
then prints a formatted salary statement.

IMPORTANT:
All rates and tax slabs in this academic program are illustrative examples.
They are NOT official Indian payroll, income-tax, EPF, or professional-tax rules.
Replace them with the rules supplied by your faculty or employer when required.
"""

# ------------------------- SAMPLE PAYROLL RULES -------------------------

PF_RATE = 12.0                 # Percentage of basic pay
PROFESSIONAL_TAX = 200.0       # Fixed monthly amount if gross salary > threshold
PROFESSIONAL_TAX_LIMIT = 15000.0

# Monthly taxable salary slabs: (upper limit, tax rate)
# Tax is calculated progressively, not by applying one rate to the full salary.
TAX_SLABS = [
    (25000.0, 0.0),             # First Rs. 25,000: 0%
    (50000.0, 5.0),             # Next Rs. 25,000: 5%
    (100000.0, 10.0),           # Next Rs. 50,000: 10%
    (None, 20.0)                # Above Rs. 100,000: 20%
]


def calculate_progressive_tax(taxable_salary):
    """Calculate tax progressively across the monthly taxable salary slabs."""
    remaining = taxable_salary
    lower_limit = 0.0
    total_tax = 0.0
    slab_details = []

    for upper_limit, rate in TAX_SLABS:
        if remaining <= 0:
            break

        if upper_limit is None:
            slab_amount = remaining
        else:
            slab_amount = min(remaining, upper_limit - lower_limit)

        slab_tax = slab_amount * rate / 100
        total_tax += slab_tax
        slab_details.append((lower_limit, upper_limit, slab_amount, rate, slab_tax))
        remaining -= slab_amount

        if upper_limit is not None:
            lower_limit = upper_limit

    return total_tax, slab_details


def calculate_overtime_pay(overtime_hours, overtime_rate):
    """Return overtime payment."""
    return overtime_hours * overtime_rate


def calculate_payroll(basic_pay, allowances, overtime_hours,
                      overtime_rate, incentives):
    """Calculate gross salary, deductions, and net salary."""
    overtime_pay = calculate_overtime_pay(overtime_hours, overtime_rate)
    gross_salary = basic_pay + allowances + overtime_pay + incentives

    provident_fund = basic_pay * PF_RATE / 100

    professional_tax = 0.0
    if gross_salary > PROFESSIONAL_TAX_LIMIT:
        professional_tax = PROFESSIONAL_TAX

    taxable_salary = gross_salary - provident_fund - professional_tax
    income_tax, tax_slab_details = calculate_progressive_tax(taxable_salary)

    total_deductions = provident_fund + professional_tax + income_tax
    net_salary = gross_salary - total_deductions

    return {
        "basic_pay": basic_pay,
        "allowances": allowances,
        "overtime_hours": overtime_hours,
        "overtime_rate": overtime_rate,
        "overtime_pay": overtime_pay,
        "incentives": incentives,
        "gross_salary": gross_salary,
        "provident_fund": provident_fund,
        "professional_tax": professional_tax,
        "taxable_salary": taxable_salary,
        "tax_slab_details": tax_slab_details,
        "income_tax": income_tax,
        "total_deductions": total_deductions,
        "net_salary": net_salary
    }
