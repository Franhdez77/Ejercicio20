print("Welcome to the cinema")
age=int(input("Write your age "))

if age<12:
    price=8000
elif 11<age<59:
    price=12000
elif age>59:
    price=9000

print(f"The price to pay is {price}")


