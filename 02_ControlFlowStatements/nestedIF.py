print("Actual Bill: ")
bill = int(input())
print(bill)
if (bill>= 1000):
    discount = ((20/100)*bill)
elif(5000<= bill< 10000):
     discount = ((10/100)*bill)
elif(1000<= bill< 50000):
     discount = ((5/100)*bill)
else:
    discount =0
print(" your payable amount: =" , bill- discount)