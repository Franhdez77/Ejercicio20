
clients=[]
total_product = []
product = []
product_buy = []


coffe_value = 4000
capuccino_value = 7000
cake_value = 6000

while True:
    total_counter2=0
    client_counter2=1
    day=int(input("Select a option: 1-Enter a client 2-Exit "))
    if day==1:
        while True:
                options=int(input("Select a option: 1-Enter 2-Exit "))
                if options ==1:
                    select_product=int(input("select a product 1-coffe 2-capuccino 3-cake "))
                    quantity =int(input("How many items "))
                    if select_product ==1:
                        total=coffe_value*quantity
                        if total >= 20000:
                            total *=0.9
                        print ("Your total is ",total)
                        total_product.append(total)
                        product_buy.append("coffe")
                        for i in range(quantity):
                            product.append("coffe")    
                    elif select_product ==2:
                        total=capuccino_value*quantity
                        if total >= 20000:
                            total *=0.9
                        print ("Your total is ",total)
                        total_product.append(total)
                        product_buy.append("capuccino")
                        for i in range(quantity):
                            product.append("capuccino")
                    elif select_product ==3:
                        total=cake_value*quantity
                        if total >= 20000:
                            total *=0.9
                        print ("Your total is ",total)
                        total_product.append(total)
                        product_buy.append("cake")
                        for i in range(quantity):
                            product.append("cake")


                if options ==2:
                    clients_counter=1
                    total_counter=0
                    coffe=product.count("coffe")
                    capuccino=product.count("capuccino")
                    cake=product.count("cake")
                    for i in range(len(total_product)):
                        print(f"{product_buy[total_counter]} total is {total_product[total_counter]}")
                        clients_counter +=1
                        total_counter +=1
                    print(f"Total is {sum(total_product)}")
                    clients.append(sum(total_product))
                    break
    else:
        for i in range(len(clients)):
            print(f"The total of the client {client_counter2} is {total_product[total_counter2]}")
            total_counter2 +=1
            client_counter2 +=1
        print(f"The total of the day is: {sum(clients)}")
        break

        

        




    







