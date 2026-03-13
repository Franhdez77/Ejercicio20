clients = []
assistance = []


for i in range(5):

    name=input("Name of member: ")
    clients.append(name)

    days=int(input("Days trained per week: "))
    if days <3:
        assistance.append("low")
    elif  3<=days<=4:
        assistance.append("medium")
    elif days<=5:
        assistance.append("high")

    minutes=float(input("minutes trained per day: "))


low=assistance.count("low")
medium=assistance.count("medium")
high=assistance.count("high")

print(f"{low} clients are in low assistance")
print(f"{medium} clients are in medium assistance")
print(f"{high} clients are in high assistance")

print (clients)