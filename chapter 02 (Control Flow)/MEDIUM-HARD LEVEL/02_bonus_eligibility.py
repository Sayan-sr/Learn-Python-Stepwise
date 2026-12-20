# Bonus Eligibility
# Input salary and years of experience.
# If salary < 50,000 and experience ≥ 5 → Eligible for bonus
# else → Not eligible


salary = float(input("enter salary: "))
years_of_experience = float(input("enter years: "))

if salary < 50000 and years_of_experience >= 5:
    print("Eligible for bonus")

else:
    print("Not eligible")