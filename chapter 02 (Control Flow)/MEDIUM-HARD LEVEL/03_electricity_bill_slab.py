# Electricity Bill Slab
# Input units:

# ≤ 100 → ₹2/unit
# 101–200 → ₹3/unit
# 200 → ₹5/unit

unit = int(input("enter units: "))

if unit <= 100:
    print(f"Payable amount: {unit * 2} ")

elif unit <= 200:
    print(f"Payable Amount: {unit * 3}")

else:
    print(f"Payable Amount: {unit * 5}")

