it_egyption=input("Are you egyption type(Yes)or (NO)").lower()
if it_egyption=="yes":
  print("good that is first step")
  it_18=input("Are you above 18 type(Yes)or (NO)").lower()
  if it_18== "yes":
    print("you can have id")
  else:
    print("sorry you have to be 18 or order")
else:
  print("This service is for Egyptians only")