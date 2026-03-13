print ("SCHEDULE 00 TO 23")
hour=int(input("select a hour "))
if 6<=hour<=11:
    time="in the morning"
elif 12<=hour<=17:
    time="in the afternoon"
elif 18<=hour<=22:
    time="in the night"
else:
    time="out of range"

print(f"The hour is {time}")