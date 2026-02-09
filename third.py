time=int(input("Enter time in 24 hour format: "))
if time<=12:
    print("Good Morning")
elif time<=18:
    print("Good Afternoon")
elif time<=22:
    print("Good Evening")
elif time<=24:
    print("Good Night")
else:
    print("Invalid Input")