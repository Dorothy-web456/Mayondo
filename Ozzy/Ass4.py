# # if the gross pay is 300000 and below, no tax
# 700,000 to 300,001 is subjected to NSSF
# 700,000 tax plus NSSF 
# Non local, you pay 30%

def calculate_tax(gross_pay, is_local):
    nssf_rate = 0.05  # 5% NSSF
    tax = 0

    if gross_pay <= 300000:
        tax = 0
    elif gross_pay <= 700000:
        tax = gross_pay * nssf_rate  # Only NSSF
    else:
        tax = (gross_pay * 0.1) + (gross_pay * nssf_rate)  # 10% tax + NSSF

    if not is_local:
        tax += gross_pay * 0.3  # Add 30% for non-locals

    return tax

# 🚀 Run the calculator
try:
    gross_input = float(input("Enter your gross pay: "))
    residency_input = input("Are you local or non-local? ").strip().lower()

    if residency_input == "local":
        is_local = True
    elif residency_input == "non-local":
        is_local = False
    else:
        raise ValueError("Invalid residency status. Please enter 'local' or 'non-local'.")

    result = calculate_tax(gross_input, is_local)
    print(f"Your total tax is: UGX {result:,.0f}")

except ValueError as e:
    print(f"Error: {e}")



