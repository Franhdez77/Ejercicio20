hours=int(input("how many hours do you stay in the parking lot? "))
first_hour = 5000
additional = 3000
if hours ==1:
    total=first_hour
else:
    total=first_hour+(additional*(hours-1))

print("The price is", total)
