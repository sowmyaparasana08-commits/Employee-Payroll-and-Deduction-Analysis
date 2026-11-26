# Employee-Payroll-and-Deduction-Analysis
Employee Payroll and Deduction Analysis
Student Information
- Name: P.Sowmya
- Roll Number: N26V01A0316
- Branch: CSE
- Section:section-4
- Case Study Title: Employee Payroll and Deduction Analysis
1. Problem Statement
Develop a Python program to calculate an employee's gross salary from basic
pay, allowances, overtime payment, and incentives. Apply deductions including
provident fund, professional tax, and progressive income tax. Finally, generate
a formatted salary statement showing gross salary, each deduction, total
deductions, and net salary.
2. Objectives
1. Accept employee details and salary components.
2. Calculate overtime payment from overtime hours and hourly rate.
3. Calculate gross salary.
4. Calculate provident fund based on basic pay.
5. Apply professional tax according to the sample condition.
6. Calculate income tax progressively across salary slabs.
7. Calculate total deductions and net salary.
8. Display a clear, formatted salary statement.
3. Assumptions and Sample Rules
Important: The rates and slabs below are illustrative assumptions for this
academic programming exercise. They are not official Indian income-tax, EPF,
or professional-tax rules. Actual payroll rules depend on applicable law,
location, employee eligibility, tax regime, exemptions, and employer policy.
Use the values specified by your faculty if they differ.
Earnings
- Gross salary = Basic pay + Allowances + Overtime pay + Incentives.
- Overtime pay = Overtime hours × Overtime rate per hour.
- All entered values are non-negative.
- Allowances and incentives are entered as monthly totals.
Deductions
- Provident Fund (PF) = 12% of basic pay.
- Professional tax = Rs. 200 if gross salary is greater than Rs. 15,000;
  otherwise, it is zero.
- Taxable salary for this sample = Gross salary - PF - Professional tax.
- Progressive monthly income-tax slabs:
Monthly taxable salary portion	Rate
First Rs. 25,000	0%
Next Rs. 25,000 (Rs. 25,001-50,000)	5%
Next Rs. 50,000 (Rs. 50,001-100,000)	10%
Above Rs. 100,000	20%


Tax is calculated progressively: each rate applies only to the portion of
salary within its slab. The full taxable salary is not taxed at one single rate.
- Total deductions = PF + Professional tax + Income tax.
- Net salary = Gross salary - Total deductions.
- No other deductions, exemptions, reimbursements, or statutory adjustments
  are included in this simplified model.
4. Algorithm
1. Start.
2. Read employee name, employee ID, and pay month.
3. Read basic pay, allowances, overtime hours, overtime rate, and incentives.
4. Validate that all numeric inputs are non-negative.
5. Calculate overtime pay = overtime hours × overtime rate.
6. Calculate gross salary by adding basic pay, allowances, overtime pay,
   and incentives.
7. Calculate PF as 12% of basic pay.
8. If gross salary is greater than Rs. 15,000, set professional tax to
   Rs. 200; otherwise set it to zero.
9. Calculate taxable salary = gross salary - PF - professional tax.
10. Calculate income tax progressively using the four tax slabs.
11. Calculate total deductions = PF + professional tax + income tax.
12. Calculate net salary = gross salary - total deductions.
13. Display the formatted salary statement.
14. Stop.
5. Flowchart
             +----------------+
             |     START      |
             +----------------+
                     |
                     v
       +-----------------------------+
       | Read employee details and   |
       | salary components           |
       +-----------------------------+
                     |
                     v
       +-----------------------------+
       | Validate numeric inputs     |
       +-----------------------------+
                     |
                     v
       +-----------------------------+
       | Calculate overtime pay      |
       | hours x hourly rate         |
       +-----------------------------+
                     |
                     v
       +-----------------------------+
       | Calculate gross salary      |
       | basic + allowances + OT     |
       | + incentives                |
       +-----------------------------+
                     |
                     v
       +-----------------------------+
       | Calculate PF = 12% of basic |
       +-----------------------------+
                     |
                     v
       +-----------------------------+
       | Gross salary > Rs. 15,000?  |
       +-----------------------------+
                /           \
              Yes            No
               |              |
               v              v
       +---------------+  +---------------+
       | PT = Rs. 200  |  | PT = Rs. 0    |
       +---------------+  +---------------+
               \              /
                \            /
                     v
       +-----------------------------+
       | Taxable salary = gross - PF |
       | - professional tax          |
       +-----------------------------+
                     |
                     v
       +-----------------------------+
       | Calculate progressive       |
       | income tax by slabs         |
       +-----------------------------+
                     |
                     v
       +-----------------------------+
       | Total deductions = PF + PT  |
       | + income tax                |
       +-----------------------------+
                     |
                     v
       +-----------------------------+
       | Net salary = gross - total  |
       | deductions                  |
       +-----------------------------+
                     |
                     v
       +-----------------------------+
       | Display salary statement    |
       +-----------------------------+
                     |
                     v
             +----------------+
             |      STOP      |
             +----------------+
6. Pseudocode
START

READ employee_name, employee_id, pay_month
READ basic_pay, allowances
READ overtime_hours, overtime_rate
READ incentives

overtime_pay = overtime_hours * overtime_rate

gross_salary = basic_pay + allowances
               + overtime_pay + incentives

provident_fund = basic_pay * 12 / 100

IF gross_salary > 15000:
    professional_tax = 200
ELSE:
    professional_tax = 0

taxable_salary = gross_salary
                 - provident_fund
                 - professional_tax

income_tax = 0
APPLY 0% to first Rs. 25,000
APPLY 5% to next Rs. 25,000
APPLY 10% to next Rs. 50,000
APPLY 20% to amount above Rs. 100,000

total_deductions = provident_fund
                   + professional_tax
                   + income_tax

net_salary = gross_salary - total_deductions

DISPLAY formatted salary statement

STOP
7. Python Source Code
The complete program is in [`employee_payroll.py`](employee_payroll.py).

It uses Python variables, arithmetic operators, conditional statements,
loops, functions, lists, tuples, and formatted output. No external packages
are required.
8. How to Execute
Requirement: Python 3 installed on your computer.
1. Download or clone this project.
2. Open a terminal or command prompt in the project folder.
3. Run:
python employee_payroll.py
On some systems, use:
python3 employee_payroll.py
4. Enter the employee details and monthly salary components.
5. Review the formatted salary statement.
9. Test Cases
The following expected results use the illustrative rules in this README.
Test	Basic	Allowances	OT hours × rate	Incentives	Gross salary	PF	PT	Income tax	Net salary
1 - Lower salary	20,000	3,000	0 × 0	0	23,000.00	2,400.00	200.00	0.00	20,400.00
2 - Mid salary	30,000	10,000	5 × 200	2,000	43,000.00	3,600.00	200.00	1,460.00	37,740.00
3 - Higher salary	50,000	20,000	10 × 300	5,000	78,000.00	6,000.00	200.00	4,180.00	67,620.00
4 - Above top slab	80,000	30,000	10 × 500	10,000	125,000.00	9,600.00	200.00	12,520.00	102,680.00
5 - Zero earnings	0	0	0 × 0	0	0.00	0.00	0.00	0.00	0.00


Input validation tests
- Entering a negative basic pay should display an error and ask again.
- Entering letters instead of a number should display an error and ask again.
- Entering zero for all salary components should produce zero gross salary,
  zero deductions, and zero net salary.
10. Sample Output
Example input:
Employee name: Ananya
Employee ID: EMP101
Pay month: November 2026
Basic pay: 30000
Allowances: 10000
Overtime hours: 5
Overtime rate per hour: 200
Incentives: 2000
Expected salary calculation:
                 EMPLOYEE SALARY STATEMENT

Employee Name : Ananya
Employee ID   : EMP101
Pay Month     : November 2026

EARNINGS
Basic Pay                              Rs. 30,000.00
Allowances                             Rs. 10,000.00
Overtime Pay                           Rs.  1,000.00
Incentives                             Rs.  2,000.00

GROSS SALARY                           Rs. 43,000.00

DEDUCTIONS
Provident Fund (12% of basic)          Rs.  3,600.00
Professional Tax                       Rs.    200.00
Taxable Salary                         Rs. 39,200.00

Progressive Income Tax:
First Rs. 25,000 at 0%                 Rs.      0.00
Next Rs. 14,200 at 5%                  Rs.    710.00

Income Tax                             Rs.    710.00
TOTAL DEDUCTIONS                       Rs.  4,510.00
NET SALARY / TAKE-HOME PAY             Rs. 38,490.00
The expected figures above are based on the sample rules. Run the Python
program to generate the complete formatted statement.
11. Conclusion
The Employee Payroll and Deduction Analysis program calculates gross salary
from basic pay, allowances, overtime, and incentives. It applies sample
provident fund and professional-tax deductions and calculates income tax
progressively across salary slabs. It then displays total deductions and net
take-home salary in a formatted salary statement. The case study demonstrates
the practical use of Python arithmetic, conditions, loops, functions, and
input validation.
12. Suggested Repository Structure
Python-Activity-Based-Learning/
|
+-- Employee-Payroll-Deduction-Analysis/
|   |
|   +-- employee_payroll.py
|   +-- README.md
|   +-- sample_output.txt
|
+-- README.md
+-- consolidated_report.pdf
For the full assignment, include actual execution screenshots and add this
case study to the consolidated PDF report. The main GitHub repository should
be named Python-Activity-Based-Learning, as specified in the instructions.
