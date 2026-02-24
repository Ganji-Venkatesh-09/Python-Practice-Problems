
""" 
1️⃣ Bank Offer System
Take:
income
credit_score
existing_loan (True/False)
Loan approved if:
(income > 50000 AND credit_score > 700)
OR
(income > 80000 AND NOT existing_loan)
"""
income=int(input("Enter Your Income: "))
credit_score =int(input("Enter Credit Score: "))
existing_loan=input("Did you have existing loan?(True/false): ")
if (income>50000 and credit_score>700) or (income>80000 and not existing_loan=="True"):
    print("Loan is approved")
else:
    print("Loan is not approved")

""" 
2️⃣ Website Login Security
Take:
username
password
account_locked (True/False)
Allow login if:
(username == "admin" OR username == "manager")
AND
password == "Secure@123"
AND
NOT account_locked
"""
username=input("Enter Your Username: ")
password=input("Enter Your Password: ")
account_locked=input("Did you locked your account? (True/False): " )=="True"
if (username=="admin" or username=="manager") and (password=="Secure@123" and not account_locked): 
      print("User login sucess!")
else:
    print("User login Un-sucess!")

""" 
3️⃣ Shopping Festival Discount
Take:
cart_amount
is_member (True/False)
coupon_code
Apply 20% discount using -= if:
(cart_amount ≥ 3000 AND is_member is True)
OR
(coupon_code in ["SAVE20", "FEST50"])
"""
cart_amount=int(input('Enter cart amount:'))
is_member=input("Did is member?(True/False): ")
coupon_code=input("Enter coupon code (if any): ")
if (cart_amount>=3000 and is_member=="True") or (coupon_code in ["SAVE20", "FEST50"]):
    cart_amount -= cart_amount*0.20
    print("Final cart amount: ",cart_amount)
else:
    print("No discount applied. Final cart amount:", cart_amount)

""" 
4️⃣ Student Scholarship
Take:
marks
attendance
sports_quota (True/False)
Scholarship granted if:
(marks ≥ 85 AND attendance ≥ 90)
OR
(sports_quota is True AND NOT marks < 50)
"""
marks=int(input("Enter marks: "))
attendance=int(input("Enter attendance: "))
sports_quota=input("Enter sports quota (True/False): ")
if (marks>=85 and attendance>=90) or (sports_quota==True and not marks<50):
    print("Scholarship granted")
else:
    print("Scholarship NOT granted")

""" 
5️⃣ Password Strength Checker
Take password input.
Strong if:
(length ≥ 8 AND ("@" in password OR "#" in password))
AND
NOT "123" in password
"""
password=input("Enter your password: ")
if len(password)>=8 and ("@" in password or "#" in password) and "123" not in password:
    print("Your pasword is STRONG")
else:
    print("Your password is WEAK..")

""" 
6️⃣ Salary Bonus Calculation
Take:
salary
performance_rating
years_of_service
Increase salary using += 5000 if:
(performance_rating ≥ 4 AND years_of_service ≥ 3)
OR
(salary > 100000 AND NOT performance_rating < 3)
"""
salary=int(input("Enter your salary: "))
performance_rating=int(input("Enter performance rating: "))
years_of_service=int(input("Enter years of service: "))
if (performance_rating>=4 and years_of_service>=3) or (salary>100000 and not performance_rating<3):
    salary += 5000 
    print("Final increae salary:",salary)
else:
    print("Final salary", salary)

""" 
7️⃣ App Access Control
Take:
subscription_status
trial_days
account_suspended (True/False)
Access allowed if:
(subscription_status == "active" OR trial_days > 0)
AND
NOT account_suspended
"""
subscription_status=input("Enter subscription status:")
trial_days=int(input("Enter trial days:"))
account_suspended=input("Did you suspended your account?(True/False):")=="True"
if (subscription_status=="active" or trial_days>0)and not account_suspended:
    print("App access")
else:
    print("App NOT access")

""" 
8️⃣ Weekend Restaurant Offer
Take:
day
bill_amount
is_member (True/False)
Apply 10% discount if:
(day in ["Saturday", "Sunday"] AND bill_amount ≥ 2000)
OR
(is_member is True AND NOT day == "Monday")
"""
day=(input("Enter which day:"))
bill_amount=int(input("Enter your bill amount:"))
is_member=input("Are you member?(True/False):")
if (day in ["Saturday", "Sunday"] and bill_amount >=2000) or (is_member=="True" and not day != "Monday"):
    bill_amount-=bill_amount*0.10
    print("Final bill amount after 10% discount:",bill_amount)
else:
    print("Final bill ammount:",bill_amount)
    

""" 
9️⃣ Online Course Certificate
Take:
course_completed (True/False)
exam_passed (True/False)
assignments_submitted (True/False)
Certificate issued if:
(course_completed AND exam_passed)
AND
(assignments_submitted OR NOT exam_passed is False)
"""
course_completed=input("Did you completed you course?(True/False):")
exam_passed=input("Did you passed your exam?(True/False):")
assignment_submited=input("Did you submited your assignment?(True/False):")
if (course_completed and exam_passed) and (assignment_submited or not exam_passed==False):
    print("Online course completed")
else:
    print("Online course NOT completed")

""" 
🔟 Banking Withdrawal Rule
Take:
balance
withdrawal_amount
account_frozen (True/False)
Allow withdrawal if:
(withdrawal_amount ≤ balance AND withdrawal_amount > 0)
AND
NOT account_frozen
Deduct using -=.
"""
balance=int(input("Enter your balance:"))
withdrawal_amount=int(input("Enter withdrawal amount:"))
account=input("your acount is forze?(yes/no):")
if (withdrawal_amount <= balance and withdrawal_amount>0) and not account==True:
    balance -=balance
    print("Allow final withdrawal amount", balance)
else:
    print("NOT allowed withsrawal amount", balance)

""" 
1️⃣1️⃣ Email Registration
Take email input.
Valid only if:
("@" in email AND "." in email)
AND
NOT email.endswith("@spam.com")
"""
email=input("Enter your E-Mail:")
if ("@" in email and "." in email) and  not email.endswith ("@spam.com"):
    print("Valid E-mail")
else:
    print("Valid E-Mail NOT")

""" 
1️⃣2️⃣ Employee Promotion
Take:
performance_score
leadership_training (True/False)
warning_letter (True/False)
Promote if:
(performance_score ≥ 85 AND leadership_training is True)
OR
(performance_score ≥ 90 AND NOT warning_letter)
"""
performance_score=int(input("Enter performance score:"))
leadership_training=input("Enter leadership training (True/False):")==True
warning_letter=input("Do you have warning letter?(True/False):")
if (performance_score>=85 and leadership_training) or (performance_score>=90 and not warning_letter==False):
    print("Get employee pramotion")
else:
    print("NOT get employe pramotion")

""" 
1️⃣3️⃣ Shopping Reward Points
Take purchase_amount.
Start points = 0.
If purchase_amount ≥ 1000 → += 100
If purchase_amount ≥ 5000 → += 500
Use separate if statements.
"""
purchas_amount=int(input("Enter purchas amount:"))
start_points=0
if purchas_amount>=1000:
    start_points+=100
    if purchas_amount>=5000:
     start_points+=500
    print("Shoping reward points:",start_points)
else:
    print("No shoping reward points",start_points)

""" 
1️⃣4️⃣ Account Blocking System
Take:
failed_attempts
admin_override (True/False)
Block account if:
(failed_attempts ≥ 3 AND NOT admin_override)
OR
(failed_attempts ≥ 5)
"""
failed_attempts=int(input("Enter your failed attempts:"))
admin_override=input("Are you override(True/False):")
if (failed_attempts>=3 and not admin_override==False) or (failed_attempts>=5):
    print("Account is blocking")
else:
    print("account is NOT blocking")

""" 
1️⃣5️⃣ Ticket Booking System
Take:
age
is_student (True/False)
day
Discount if:
(age < 18 OR is_student is True)
AND
(day in ["Saturday", "Sunday"])
"""
age=int(input("Enter your age:"))
is_student=input("Are you student?(True/False):")==True
day=input("Enter your booking day?")
if (age>=18 or is_student) and (day in ["saturday", "sunday"]):
    print("Ticket is booked")
else:
    print("Ticket is NOT booked")

""" 
1️⃣6️⃣ Job Eligibility
Take:
degree
experience_years
certified (True/False)
Eligible if:
(degree in ["BTech", "MCA"] AND experience_years ≥ 2)
OR
(certified is True AND NOT experience_years < 1)
"""
degree=input("Enter your qualification:")
experience_years=int(input("Enter your experience:"))
certified=input("Are you certified?(True/False):")
if (degree in ["B.Tech", "MCA"] and experience_years>=2) or (certified==True and not experience_years<=1):
    print("Job eligibility")
else:
    print("NOT eligible for job")

""" 
1️⃣7️⃣ Gym Entry
Take:
membership_active (True/False)
premium_member (True/False)
banned (True/False)
Allow entry if:
(membership_active AND premium_member)
OR
(membership_active AND NOT banned)
"""
membership_active=input("Membership is active?(True/False):")
premium_member=input("Are you premium member?(True/False):")
banned=input("You are banned?(True/False):")
if (membership_active and premium_member) or (membership_active and not banned):
    print("Gym entry")
else:
    print("NOT entry in gym")

""" 
1️⃣8️⃣ Mobile Unlock
Take:
fingerprint_match (True/False)
pin
system_locked (True/False)
Unlock if:
(fingerprint_match OR pin == 4321)
AND
NOT system_locked
"""
fingerprint_match=input("Did you matched your fingerprint?(True/False):")
pin=int(input('Enter your pin:'))
system_locked=input("Your system was locked?(True/False):")
if (fingerprint_match or pin==4321) and not system_locked==False:
    print("Mobile unlock")
else:
    print("Mobile NOT unlock")

""" 
1️⃣9️⃣ Order Delivery
Take:
address
payment_status
high_risk_area (True/False)
Deliver if:
(payment_status == "paid" AND NOT high_risk_area)
OR
("VIP" in address AND payment_status == "pending")
"""
adress="VIP"
payment_status="paid"
high_risk_area=True
payment_status="pending"
if (payment_status=="paid" and not high_risk_area) or ("VIP" in adress and payment_status=="pending"):
    print("Order delivry")
else:
    print("Order NOT deliver")

""" 
2️⃣0️⃣ Scholarship Renewal
Take:
previous_marks
new_marks
disciplinary_action (True/False)
Renew if:
(previous_marks ≥ 80 AND new_marks ≥ 80)
AND
NOT disciplinary_action
"""
previous_marks=80
new_marks=80
disciplinary_action=True
if (previous_marks>=80 and new_marks>=80) and not disciplinary_action==False:
    print("Scholarship Renewal")
else:
    print("NOT scholarship renewal")
































