
"""
    Git commands 
    
    1. allready created repo on remote clone it 
    git clone(repo link)
    [cd commmand for change directory]
    git status
    git add or git add . or gitt add -v 
    git commite
    git push 
    
    
    2. Build project on terminal then push the allready created repositiry on remote 
    
    Create one folder in terminal 
    Copy the link on allready created repo 
    git remote add origin (repo link)    .....for tracking and conect terminal folder to remote folder
    git remote -v          ......for check that repo are created or not 
    # after conect remote repo atomatically created one branch with name is main or master
    git branch -m venkybranch               .....for change name in allready created repo branch , create new branch name and shift branch 
    git push origin (branch name)
    
    
    3.   BRANCH COMMANDS 
    
    git branch                  .........
    git checkout (branch name )                     .........for shift one branch to another branch 
    git branch -d (branch name)                     .................  for delete branch 
    git checkout -b (new branch)                       .. ......... create new branch 


    4. proces of adding , created and updated all files are any code ...
    
    #Allready created repo clone that process in adding and update etc....
    1. git clone 
    2. git status 
    3. git add . or git add (file name)
    4. git commit -m ""
    5. git push 

    
    5. process for build project in terminal and then push on already created repo on remote
    
    #take on folder in terminal
    1. git remote add origin (repo link)
    2. git remote -v
    3. git branch 
    4. git add . or git add (file name)
    5. git commit -m " "
    6. git push origin (branch name)

    """
    
    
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



































    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    