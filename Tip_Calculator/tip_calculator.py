bill = float(input("Enter the total bill amount: $"))
tip_percentage = int(input("Enter the tip percentage you would like to give: "))
people = int(input("Enter the number of people to split the bill: "))

bill_with_tip = bill * (tip_percentage / 100) + bill
print(f"Total bill with tip: ${round(bill_with_tip/people,2)} per person.")