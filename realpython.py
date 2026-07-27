##################################
#=======LIST PART 2=============
##################################
from ctypes.macholib import framework

# # clear()
# a = [1,2,3,4]
# a.clear()
# print (a)
#
# # copy ()
# b = [1,2,3,4]
# c = b.copy()
# print (b) # Main list
# print (c) # copied list
#
# b.append(5)
# print (b)
# print (c)
#
# # count()
#
# d = [1,2,3,4,3,9,1,1,2,1]
# print (d.count(1))
#
# # index
# e = ["ramy","rawan","reem"]
# print (e.index("rawan"))
#
# # insert()
# f = [1,2,3,4,5]
# f.insert(3,"rony")
# f.insert(-1,"Raghda")
# print (f)
#
# # pop()
# # return the element and remove it from the list
# g = [1,2,3,4,5]
# print (g.pop(-2))
# print (g)
# ####################################################
# #  TUPLE
# ####################################################
# # [1] Tuple Items are enclosed in paranthese
# # [2] You can remove the parantheses if you want
# # [3] Tuple are ordered , to use index to access item
# # [4] Tuple are  immutable => you cannot add or  delete
# # [5] Tuple items is not unique (elements can be repeated)
# # [6] tuple can have different data types
# # [7] Operators used in strings and lists are available in tuples
# ####################################################
# # tuple syntax and type test
# myTuple1 = ("Esraa","Rawan")
# myTuple2 = "Raghda","Romba"
#
# print (type(myTuple1))
# print (type(myTuple2))
#
# # Tuple indexing
# myTuple3 = (1,2,3,4,5)
# print(myTuple3[0])
# print(myTuple3[-1])
# print(myTuple3[-2])
#
# # Tuple assign values
# myTuple4 = (1,2,3,4,5)
# # myTuple4[2]="Three" # "Tuple object does not support item assignment or delet
# # print (myTuple4)
#
# # Tuple items
# myTuple5 = ("Rawan","Rawan",3,4,5, True, 100.5)
# print(myTuple5[1])
# print(myTuple5[-1])
# ###################################################
#
# # Tuple with one element
# T1 = ("Rawan",)
# T2 = "Raghda", #بنحط فاصله علشان يفهم ان ده tuple و ليس string
# print(type(T1))
# print(type(T2)) # tuple
# print(len(T1))
# print(len(T2))
#
# # Tuple concatenation
# a = (1,2,3,4,5)
# b = (6,7,8,9,10)
# c = a + b
# d = a + ("A", "B", True) + b
# print(c)
# print(d)
# # Tuple , list , string repeat (*)
#
# S = "Osama "
# L = [1,2]
# T = ("A","B")
#
# print(S*6)
# print(L*3)
# print(T*3)
#
# # Method =>  count() بيعد الغنصر ده موجود كام مره
# # => index  لو عاوزه اعرف مكان عنصر
# # print ("The position of the element at index :" + S.index("B"))
# print ("The position of the element at index :{}".format(T.index("B")))
# print ("The position of the element at index :%s" % T.index("A"))
# print (f"The position of the element at index : {T.index("B")}")
# #######################################################################
#
# # Tuple Destruct
# a = ("A", "B", "C")
#
# x , y , z = a
# print (x)
# print (y)
# print (z)
# #######################################################################
# #=================== SET ==============================================
# #######################################################################
# # [1] Set items are enclosed in curly braces
# # [2] Set items are not ordered and not indexed
# # [3] Set indexing and slicing cannot be done
# # [4] Set has only immutable data type ( numbers , string , tuple ) list and dict are not
# # [5] Set items is unique
# #######################################################################
# # Not ordered and not indexed
# mySET = {"Osama","Ahmed",100}
# print (mySET)
# # print (mySET[0])
#
# # SLICING CANNOT BE DONE
# mySET2 = {1,2,3,4,5}
# # print (mySET2[0:3])
#
# # Has only immutable data types
# # myset3 = {"Osama",100,100.5, True , [1,2,3]} # unhashable type: 'list'
# myset3 = {"Osama",100,100.5, True , (1,2,3)}
# print (myset3)
#
# # items is unique
# mts_one = {1,2,1,"RAWAN", 3,4,"RAWAN"}
# print (mts_one)
#
# # clear()
# # union() or |
# # add()
# # copy()
# # remove() بطلع error لو اديته العنصر ده و مكنش موجود
# # discard() زي الريموف يس حلت المشكله لو العنصر مش موجود
# # pop() بتشيل عنصر عشوائي لان هنا مش بستخدم ال index ف مش هعرف احدد العنصر
# # update()
# j = {1,2,3}
# k = {1,"A","B",2}
# j.update(["Html","Css"]) # can take update from list
# j.update(k)
# print (j)
# # difference()
# a = {1,2,3,4,5}
# b = {1,2,"Osama","Ahmed"}
# print (a)
# print ((a.difference(b)))
# print (a)
# print ("=" * 40) # separator
#
#
# # difference_update()
#
# c = {1,2,3,4,5}
# d = {1,2,"Osama","Ahmed"}
# print (c)
# c.difference_update(d)
# print (c)
# print ("=" * 40)
# ##############################
# # intersection ()
# e = {1,2,3,4,"X"}
# f = {"Osama","X",2}
# print (e)
# print (e.intersection(f)) # e&f
# print (e)
# print ("=" * 40)
# ##############################
# # intersection_update()
# e = {1,2,3,4,"X", "RAWAN"}
# f = {"RAWAN","X",2}
# print (e)
# e.intersection_update(f)
# print (e)
# print ("=" * 40)
# ##############################
# # symmetric_difference()
# i = {1,2,3,4,5,"X"}
# j = {"Osama", "Zero",1,2,4}
# print (i)
# print (i.symmetric_difference(j))
# print (i)
# print ("=" * 40)
# ##############################
# # symmetric_difference_update()
# i = {1,2,3,4,5,"X"}
# j = {"Osama", "Zero",1,2,4,"X"}
# print (i)
# i.symmetric_difference_update(j)
# print (i)
# print ("=" * 40)
# ##############################
# # issuperset()
#
# a={1,2,3,4}
# b={1,2,3}
# c={1,2,3,4,5}
# print(a.issuperset(b)) # all elements in b found in a => True
# print(a.issuperset(c))
# print ("=" * 40)
# ##############################
# # issubset()
# d={1,2,3,4}
# e={1,2,3}
# f={1,2,3,4,5}
# print (d.issubset(e)) # False
# print (d.issubset(f)) # True
# print ("=" * 40)
# ##############################
# # isdisjoint()
# g = {1,2,3,4}
# h = {1,2,3}
# i  = {10,11,12}
# print (g.isdisjoint(h)) # False
# print (g.isdisjoint(i)) # True
# print ("=" * 40)
################################
# ======== DICTIONARY ==========
# ##############################
# [1] Dict items are enclosed in curly braces
# [2] Dict items contains key : value
# [3] Dict key need to be immutable => (Number , string , Tuple) list not allowed
# [4]
# [5]
# [6]
################################

# Dictionary
user =  {
    "Name" : "Rawan",
    "Age" : 19,
    "Country" : "EGYPT",
    "skills" : ["Html","Css","Js"],
    "Rating" : 10.5
}
print (user)
print (user["Rating"])
print (user.get("Rating"))

print(user.keys())
print(user.values())
############################
# TWO-DIMENSIONAL DICTIONARY
############################

languages = {
    "one":{
        "name":"HTML",
        "Progress":"80%",
    },
    "two":{
        "name":"CSS",
    },
    "three":{
        "name":"JavaScript",
    }
}
print (languages)
print (languages["three"])
print (languages["one"]["Progress"])
# Dictionary length
print (len(languages))
print (len(languages["one"]))

# create Dict from variables
frameworkone = {
    "name":"FrameworkOne",
    "progress":"80%"
}
frameworktwo = {
    "name":"FrameworkTwo",
    "progress":"70%"
}
frameworkthree = {
    "name":"FrameworkThree",
    "progress":"60%"
}

ALLframeworks = {
    "one":frameworkone,
    "two":frameworktwo,
    "three":frameworkthree
}
print (ALLframeworks)
#########################################
# ======= DICT METHODS =======
#########################################

# clear()
# update()
member ={
    "name": "Rawan"
}
print (member)
member["age"] =19
print (member)
member.update({"city":"cairo"})
print (member)
print ("="*50)
####################################
# copy ()
main = {
    "name":"Rawan"
}
b = main.copy()

print (b)
main.update({"Skills":"boxing"})
print (main)
print (b)

# keys() + values ()

print (main.keys())
print (main.values())
#############################
# methods part 2
#############################

# setdefult()
user = {
    "Name" : "Rawan"
}
print (user)
print (user.setdefault("Name","Ali"))
print (user)
print (user.setdefault("Age",19))
print (user)
print ("="*50)
########################
# popitem()
member = {
     "Name" : "Rawan",
    "Age" : 19
 }
print (member)
member.update({"city":"cairo"})
print(member.popitem())
print ("="*50)
########################

# items()
view = {
    "Name" : "Rawan",
    "Skills" : "boxing"
}
allitems = view.items()
print (view)
view["age"] = 19
print (allitems)
print("="*50)
############################################
############################################
# fromkeys()
a = ("Mykeyone","Mykeytwo","Mykeythree")
b = "x" , "b" ,"n"
print(dict.fromkeys(a,b))
############################################
############################################

# ========== BOOLEAN ================

############################################


name = ""
print (name.isspace()) # False
print (100>200)
print (100>90)

# True values
print(bool("Osama"))
print(bool(100))
print(bool(True))
print(bool([1,2,3,4,5]))
print("="*50)

# False values
print(bool(0))
print (bool(""))
print(bool(''))
print(bool([]))
print(bool({}))
print(bool(False))
print(bool(None))
print("="*50)
################################

# and

age =36
country = "Egypt"
rank =10
#
# print(age>16)
# print(country=="Egypt")
# print(age>=16 and country=="Egypt" and rank>=10)
# print(age>=16 and country=="Egypt" and rank<10)
#
# print(age>=16 or country=="Egypt")
# print(age==16 or country=="Egypt")
# print(age<7 or country=="arg")

# print(age>16)
# print(not age>16)

########################################
# Assignment operator
# =
# +=
# -=
# *=
# /=
# **=
# %=
# //=

x = 10
y = 20
z = x+y
print (z)

print (x)








