## Inputs we nedd from the user 
# Total rent
# Total food ordered for snacking 
# electricity units spend 
# charge per unit 
# Person living in flat

## output 
# Total amount you've to pay is 

rent = int(input("Enter yoyr flat rent = "))
food = int(input("Enter the amount of food = "))
electricity_spend = int(input("Enter the total of electricity spend = "))
charge_per_unit = int(input("Enter the charge per unit = "))
persons = int(input("Enter the number of persons living inn the flat = "))

total_bill = electricity_spend * charge_per_unit

output = (food + rent + total_bill) / persons

print("Each person will pay = " , output)