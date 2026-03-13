flavor=[]
order_counter = 1

for i in range(5):
    print(f"Welcome client {order_counter}")
    print("1-CHOCOLATE")
    print("2-VANILLA")
    print("3-STRAWBERRY")
    flavor_selection=(int(input("select a flavor: ")))
    if flavor_selection==1:
        flavor.append("chocolate")
        order_counter+=1
    elif flavor_selection==2:
        flavor.append("vanilla")
        order_counter+=1
    elif flavor_selection==3:
        flavor.append("strawberry")
        order_counter+=1

chocolate=flavor.count("chocolate")
vanilla=flavor.count("vanilla")
strawberry=flavor.count("strawberry")
print(f"The chocolate has been selected {chocolate} times ")
print(f"The vanilla has been selected {vanilla} times ")
print(f"The strawberry has been selected {strawberry} times ")