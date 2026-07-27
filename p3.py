#########################################
# ======== COMPARISON OPERATORS =========
##########################################
# [ == ]
# [ != ]
# [ > ]
# [ < ]
# [ >= ]
# [ <= ]
###########################################
# ========== TYPE CONVERSION ===========
###########################################
# str()
# a = 10
# print(a)
# print(type(a))
# print(type(str(a)))
#
# # tuple()
# b ="Rawan" # string
# c = [1,2,3,4,5] # list
# d ={"A","B","C","D","E"} #set
# e ={"A":1,"B":2} # Dict
# print(tuple(b))
# print(tuple(c))
# print(tuple(d))
# print(tuple(e))
# # print(tuple(500)) # TypeError: 'int' object is not iterable
# print("="*50)
# #####################################
# # list()
# b ="Rawan" # string
# c = (1,2,3,4,5) # tuple
# d ={"A","B","C","D","E"} #set
# e ={"A":1,"B":2} # Dict
# print(list(b))
# print(list(c))
# print(list(d))
# print(list(e))
# print("="*50)
# #######################################
# # set()
# b ="Rawan" # string
# c = (1,2,3,4,5) # tuple
# d =["A","B","C","D","E"] # list
# e ={"A":1,"B":2} # Dict
# print(set(b))
# print(set(c))
# print(set(d))
# print(set(e))
# print("="*50)
# #####################################
# # dict()
#
# c = (("A",1),("B",2),("C",3)) # tuple
# d = [["one",1],["two",2]] # list
# # e ={{"A",1},{"B",2}} # set
# print(dict(c))
# print(dict(d))
# # print(dict(e)) TypeError: unhashable type: 'set'
# ######################################################
# ============ USER INPUT =============
########################################################
#
# fname = input("What\'s your first name? ")
# mname = input("What's your middle name? ")
# lname = input("What's your last name? ")
# fname = fname.strip().capitalize()
# mname = mname.strip().capitalize()
# lname = lname.strip().capitalize()
# print(f"Hello {fname} {mname:.1s} {lname}") # using formating
# # strip() remove the spaces
#
# print ("#"*40)


#################################################################
# ================== PRACTICAL SLICE EMAIL ====================
#################################################################

thename = input ("What is your name?").strip().capitalize()
theemail = input ("What is your email?").strip()

theuserName = theemail[:theemail.index('@')]
website = theemail[theemail.index('@')+1:]

print (f"Hello {thename} your email is {theemail} .")
print (f"Your user name is {theuserName} and your website is {website} .")

# EMAIL = "Rawan@elkomy.org"
# print(EMAIL[0:EMAIL.index('@')])
# print(EMAIL.index('@'))






