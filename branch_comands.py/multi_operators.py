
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
"""
income=int(input("Enter Your Income: "))
credit_score =int(input("Enter Credit Score: "))
existing_loan=input("Did you have existing loan?(True/false): ")
if (income>50000 and credit_score>700) or (income>80000 and not existing_loan=="True"):
    print("Loan is approved")
else:
    print("Loan is not approved")
"""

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
"""
username=input("Enter Your Username: ")
password=input("Enter Your Password: ")
account_locked=input("Did you locked your account? (True/False): " )=="True"
if (username=="admin" or username=="manager") and (password=="Secure@123" and not account_locked): 
      print("User login sucess!")
else:
    print("User login Un-sucess!")
"""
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



































    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    