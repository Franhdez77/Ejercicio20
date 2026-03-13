assistant=int(input("class attendance in the month: "))
if assistant < 5:
    attendance="low"
elif 5<=assistant<=8:
    attendance="medium" 
elif assistant>=9:
    attendance="high"

print ("the attendance is",attendance)
