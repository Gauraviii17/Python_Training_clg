money=int(input("Enter amount in INR: "))
print("Select the currency to convert to:")
print("1. USD")
print("2. EUR")
print("3. GBP")
print("4. JPY")
print("5. AUD")
choice=int(input("Enter your choice (1-5): "))
if choice==1:
    money=money/91
    print("Amount in USD:",money)
elif choice==2:
    money=money/108
    print("Amount in EUR:",money)
elif choice==3:
    money=money/125
    print("Amount in GBP:",money)
elif choice==4:
    money=money/0.59
    print("Amount in JPY:",money)
elif choice==5:
    money=money/63.18
    print("Amount in AUD:",money)
else:
    print("Invalid choice")