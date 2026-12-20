# Profit or Loss
# Input cost price and selling price.
# Print Profit / Loss / No Profit No Loss.

cp = int(input("enter cost price: "))
sp = int(input("enter selling price: "))

if cp > sp:
    print("Loss")

elif cp < sp:
    print("Profit")

else:
    print("No Profit No Loss")