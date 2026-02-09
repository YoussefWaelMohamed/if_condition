name=input("what is your name :\n")
license =bool(input("you have license"))
age=int(input("how old are you :\n"))
if(license==True and age>=18):
  print('you can drive')
else:
  print("sorry you cant dvrive")
# name = input("what is your name :\n")
# # هنا نتحقق إذا كان المستخدم كتب 'yes' أم لا
# license_input = input("do you have a license? (yes/no): ").lower()
# license = (license_input == "yes")

# age = int(input("how old are you :\n"))

# if license == True and age >= 18:
#     print('you can drive')
# else:
#     print("sorry you cant drive")