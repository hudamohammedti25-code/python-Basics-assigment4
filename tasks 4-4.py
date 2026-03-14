print("===== Bank Loan Eligibility System =====")


salary = float(input("Enter your monthly salary: "))
credit_score = int(input("Enter your credit score: "))
employment_years = int(input("Enter employment duration (years): "))

conditions_met = 0

if salary >= 3000:
    conditions_met = conditions_met + 1

if credit_score >= 650:
    conditions_met = conditions_met + 1

if employment_years >= 2:
    conditions_met = conditions_met + 1

if conditions_met == 3:
    decision = "Loan Approved"
elif conditions_met == 2:
    decision = "Conditional Approval"
else:
    decision = "Loan Rejected"

print(f"Decision: {decision}")