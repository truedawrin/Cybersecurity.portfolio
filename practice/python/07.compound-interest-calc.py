# Compound interest calculator

principle = 0
rate = 0
time = 0

while True:
    if principle <= 0: 
        principle = float(input("Enter the principle amount: "))
    elif principle <= 0:
            print("Principle can't be less than or equal to zero")

    if rate <= 0:
        rate = float(input("Enter the rate amount: "))
    elif rate <= 0:
            print("Rate can't be less than or equal to zero")


    if time <= 0:
        time = int(input("Enter time in years: "))
    elif time <= 0:
            print("Time can't be less than or equal to zero")

    total = principle * pow((1 + rate / 100), time)
    break

print(f" Balance after {time} year/s: ${total:,.2f}")
