#Using a static, dynamic and interactive function demonstrate how to calculate the net pay of an employee after deducting PAYE and NSSF

# Static function
def calculate_static_net_pay():
    gross_pay = 1000  # Static salary
    PAYE = gross_pay * 0.3  # 30% PAYE
    NSSF = gross_pay * 0.11  # 11% NSSF
    net_pay = gross_pay - (PAYE + NSSF)
    print("Static Net Pay: ",  net_pay)

calculate_static_net_pay()

# Dynamic function
def calculate_dynamic_net_pay(gross_pay, paye_rate, nssf_rate):
    PAYE = gross_pay * paye_rate
    NSSF = gross_pay * nssf_rate
    net_pay = gross_pay - (PAYE + NSSF)
    print("Dynamic Net Pay: ", net_pay)
    
print(calculate_dynamic_net_pay(1000, 0.3, 0.11))


# Interactive function
def calculate_interactive_net_pay():
    gross_pay = int(input("Enter salary: "))
    paye_rate = float(input("Enter PAYE rate (as a decimal): "))
    nssf_rate = float(input("Enter NSSF rate (as a decimal): "))
    PAYE = gross_pay * paye_rate
    NSSF = gross_pay * nssf_rate
    net_pay = gross_pay - (PAYE + NSSF)
    print("Interactive Net Pay: ", net_pay)

calculate_interactive_net_pay()