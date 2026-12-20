# Income Tax Calculator

# Input annual income.

# Apply the following tax rules:
# Income ≤ ₹2,50,000 → No tax
# ₹2,50,001 – ₹5,00,000 → 5% tax
# ₹5,00,001 – ₹10,00,000 → 20% tax
# Above ₹10,00,000 → 30% tax
# Print the tax amount.

income = int(input("enter annual income: "))

if income <= 250000:
    print("No tax")

elif income <= 500000:
    print("Tax Amount:", income * 0.05)

elif income <= 1000000:
    print("Tax Amount:", income * 0.20)

else:
    print("Tax Amount:", income * 0.30)