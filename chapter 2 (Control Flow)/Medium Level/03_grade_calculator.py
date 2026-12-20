# Grade Calculator
# Input marks:

# ≥ 90 → Grade A
# ≥ 75 → Grade B
# ≥ 60 → Grade C
# ≥ 40 → Grade D
# else → Fail

marks = int(input("enter marks: "))

if marks >= 90:
    print("Grade A")

elif marks >= 75:
    print("Grade B")

elif marks >= 60:
    print("Grade C")

elif marks >= 40:
    print("Grade D")

else:
    print("Fail")