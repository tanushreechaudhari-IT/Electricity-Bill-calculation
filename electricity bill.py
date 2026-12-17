unit = int(input("Enter a electricity bill unit:"))
if unit <=100:
    bill = unit*2
elif unit<=200:
    bill = 200 + (unit-100)*3
else:
    bill = 200 + 300 + (unit - 200)*5

if unit>1000:
    surcharge= bill*0.05
else:
    surcharge = 0
total_bill = bill + surcharge 
print("Electricty Bill:",bill)
print("surchage:",surcharge)
print("Total Bill:",total_bill)
