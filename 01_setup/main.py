for i in range(5):
 print(i)

status = 200

match status:
 case 200:
  print("success!")
 case 404:
  print("Not found")
 case _:
  print("Unknown status")

age = 1
if age<18:
 print("you are a minor")
elif age ==18:
 print("You just became adult")
else:
 print("you are an adult")
