stack={}

for i in range(6):
    product=input("write a product ")
    price=float(input("write the price "))
    stack[product]=price


for product,price in stack.items():
    if price>=10000:   
        print(product)
