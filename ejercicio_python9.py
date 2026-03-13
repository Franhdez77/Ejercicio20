services=["massage","facial","manicure"]
print("SERVICES")
print("1-MASSAGE")
print("2-FACIAL")
print("3-MANICURE")

client=int(input("What service do you want? "))

try:
    print(f"The service that you want is {services[client-1]}")
except IndexError:
    print("This service is not registered")



