print("WELCOME TO THE GYM")
age=int(input("Write your age: "))
if age<13:
    print("you can't access ")
elif 12<age<18:
    print("You are in youth class")
elif 17<age<60:
    print("You are in general class")
elif age>59:
    print("You are in senior class")
