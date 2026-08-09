import math
print("=" * 30)
print("Hello World\nMaxicruise Welcomes You.")
print("=" * 30)

firstname = input("Enter your First Name: ")
lastname = input("Enter your Last Name: ")
full = f"{firstname} {lastname}"
print("=" * 30)
print(len(full))
print(full[0])
print(full[-1])
print(full[0:3])
full_capital = full.upper()
print("=" * 30)
print(full_capital)
print("=" * 30)
print("A" in full_capital)
print("admin" not in full_capital)
print("=" * 30)
print("Application for Loan")
income = float(input("How much do you earn per month: "))
credit_score = int(input("What is your credit score: "))
student = (input("Are you a Student yes/no: ")).lower()
valid_student = student == "yes"
real_income = income + 500
print("=" * 30)
high_tier_loan = real_income > 4000 and credit_score > 800
standard_tier_loan = real_income > 2000 or credit_score > 600
eligible_for_loan = (
    high_tier_loan or standard_tier_loan) and not valid_student

loan_status = "Loan Approved" if eligible_for_loan else "Requires Manual Review"
print(f"Loan Eligibility Status: {loan_status}")
print("=" * 30)

print("=" * 30)
test_score = float(input("Test Score/100: "))
print(test_score // 10)
print(test_score % 10)
print(test_score ** 2)
round(test_score)
math.ceil(test_score)
math.factorial(5)
if test_score >= 90:
    print("Grade: A (Outstanding)")
elif test_score >= 70:
    print("Grade: B (Good Job)")
elif test_score >= 50:
    print("Grade: C (Satisfactory)")
elif test_score >= 30:
    print("Grade: D (Fair but not Good Enough)")
else:
    print("Grade: F (Needs Improvement)")
print("=" * 30)
print("--- Notification Queue ---")
for number in range(3):
    print("Attempt", number + 1, (number + 1) * ".")
for step in range(1, 10, 2):
    print("Audit Log Step:", step, step * "*")
