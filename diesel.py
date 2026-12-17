diesel = int(input("Enter Liters : "))
distance = int(input("Enter Distance :"))
if(diesel<=0 or distance<=0):
    print("Invalid Input")
else:
    inr = float((diesel / distance)*100)
    print(f"Liters/100KM :{inr:.2f}")

    miles = distance * 0.6214
    gallons = diesel * 0.2642
    ans = float(miles / gallons)
    print(f"Miles/gallons :{ans:.2f}")