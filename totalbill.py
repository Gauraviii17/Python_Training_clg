total=0
pp=[150,98,99,657,199,400,333,250,789,560,4444]
for bill in pp:
    total=total+bill
print("Total bill amount is:",total)
if total>6000:# always higher value first
    print("Congratualations ! You got 10% discount on your total bill")
    discount=total*10/100 #0.010
    total=total-discount
    print("You have received a discount of:",discount)
    print("Final bill amount after discount is:",total)
elif total>3000:
    print("Congratualations ! You got 5% discount on your total bill")
    discount=total*5/100 #0.05
    total=total-discount
    print("You have received a discount of:",discount)
    print("Final bill amount after discount is:",total)
else:
    print("Shop upto Rs.3000 to get 5% discount or Rs.6000 to get 10% discount")
    #find max and min value in the list