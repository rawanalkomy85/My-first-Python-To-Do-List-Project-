# MEMBERSHIP OPERATORS #
# in
# not in

# string
#
# name ="rawan"
# print("a" in name)
# print("r" in name)
# print("c" in name)
# print("d" not in name)
#
# print("#"*20)
#
# #################
# # list
#
# friends = ["Ahmed","Rawan","romba"]
# print("Ahmed" in friends)
# print("romba" not in friends)
#
# print("#"*20)
#################
# using in and not in with conditions
#
# countriesone = ["Egy","KSA","kuwait","libnan"]
# countriesone_discount = 80
#
# countriestwo = ["Italy","USA"]
# countriestwo_discount = 50
#
# mycountry = input("What country do you live in?").strip()
# #
# # if mycountry in countriesone:
# #     print(f"Hello you have a discount equal to ${countriesone_discount}")
# #
# # elif mycountry in countriestwo:
# #     print(f"Hello you have a discount equal to ${countriestwo_discount}")
#
# ############################################################################
#
# admins = ["Ahmed","Osama","Sameh","Manal","Rawan"]
#
# # login
# name = input("Enter your name?").strip().capitalize()
# # if name is in admin
#
# if name in admins:
#     print(f"Hello {name}, Welcome Back.")
#     option = input("Delete or update your name .").strip().capitalize()
#     print(option)
#     if option == "update":
#         thenewName = input("Update your name?").strip().capitalize()
#         print(f"Your new name is {thenewName}")
# else:
#     print("you are not admin")



grade =[12.56,15.87,90]
s= sum(grade)
l= len(grade)
avrg = s/l
print(round(avrg,1))













