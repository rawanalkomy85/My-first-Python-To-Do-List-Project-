############################################
# ===== PRACTICAL YOUR AGE FULL DETAILS ====
############################################

# # Input Age
# age = int(input("What is your age?").strip())
#
# # print(age)
# # print(type(age))
# # print(int(age))
#
# # Get age in all time units
# months = age * 12
# weeks = months * 4
# days = age * 365
# hours = days * 24
# minutes = hours * 60
# seconds = minutes * 60
# print("you lived for : ")
# print(f"{months} Months.")
# print(f"{weeks:,} Weeks.")
# print(f"{days:,} Days.")
# print(f"{hours} Hours.")
# print(f"{minutes} Minutes.")
# print(f"{seconds} Seconds.")

############################################
# ====== CONTROL FLOW ======
# ===== IF, ELIF, ELSE =====
# ===== MAKE DECISIONS =====
############################################

# uName = "Rawan"
# isStudent = input("Is Student?")
# uCountry = input("What is your country name? ").strip()
# cName = "Python Course"
# cPrice =  100
# # cDiscount = 30
#
# if uCountry == "Egypt" or uCountry == "KSA":
#
#     if isStudent == "Yes":
#          print(f"Hello {uName} Because you are from {uCountry} and student.")
#          print(f"The course \"{cName}\" price is ${cPrice - 90}")
#     else:
#         print(f"Hello {uName} Because you are from {uCountry}")
#         print(f"The course \"{cName}\" price is ${cPrice - 80}")
#
# # elif uCountry == "KSA":
# #
# #     print(f"Hello {uName} Because you are from {uCountry}")
# #     print(f"The course \"{cName}\" price is ${cPrice - 60}")
#
# else:
#
#     print(f"Hello {uName} Because you are from {uCountry}")
#     print(f"The course \"{cName}\" price is ${cPrice - 30}")


###################################################################
# == TERNARY CONDITIONAL OPERATOR ==
########################################

country = "EGY"
# if country == "EGY": print(f"The weather in {country} is 30 degree celcius. ")
# elif country == "KSA": print(f"The weather in {country} is 50 degree celcius. ")
# else: print(f"The weather in {country} is unknown. ")

##################
# short if

movierate = 18
age = 6

# if age < movierate:
#     print("Movie is not good 4u.")
# else:
#     print("Movie is good 4u , Have fun.")

print("Movie is not good 4u." if age < movierate else "Movie is good 4u , Have fun.")

# Condition if True | if condition | Else | condition if False
# ###############################################################

# collect age data
print("#"*80)
print("You can write the first letter or full name of the time unit .".center(80,"#"))
age = int(input ("Enter your age: ").strip())
## collect time unit data
unit = input ("Choose time unit : Months, Weeks, Days : ").strip().lower()
print(unit)
# get time unit
months = age * 12
weeks = months * 4
days = age * 365


if unit == "months" or unit == "m":
    print("You choosed the unit months:")
    print(f"You Lived for {months:,} Months.")
elif unit == "weeks" or unit == "w":
    print("You choosed the unit weeks:")
    print(f"You Lived for {weeks:,} Weeks.")
elif unit == "days" or unit == "d":
    print("You choosed the unit days:")
    print(f"You Lived for {days:,} Days.")










