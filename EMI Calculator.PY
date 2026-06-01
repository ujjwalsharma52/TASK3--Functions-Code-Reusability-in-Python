def calculate_emi(principal, annual_rate, years):
    monthly_rate = annual_rate / (12 * 100)
    months = years * 12

    emi = (principal * monthly_rate * (1 + monthly_rate) ** months) / \
          ((1 + monthly_rate) ** months - 1)

    return emi


loan = float(input("Enter Loan Amount: "))
rate = float(input("Enter Annual Interest Rate: "))
tenure = int(input("Enter Tenure (Years): "))

emi = calculate_emi(loan, rate, tenure)

print("Monthly EMI =", round(emi, 2))