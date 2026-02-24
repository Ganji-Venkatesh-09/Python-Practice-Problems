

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