coffe=4000
tea=3500
juice=5000

print("1-coffe=4000")
print("2-tea=3500")
print("3-juice=5000")
drink=int(input("what drink do you want? "))
quantity=int(input("How many drinks do you want? "))

if drink==1:
    total=coffe*quantity
elif drink==2:
    total=tea*quantity
elif drink==3:
    total=juice*quantity

print("The total is",total)
