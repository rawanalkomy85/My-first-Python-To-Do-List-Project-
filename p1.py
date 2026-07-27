# # print (type(10))
# # print (type(9.9))
# # print (type("hello python"))
# # print (type([1,2,3,4,5,]))
# # print (type((1,2,4,5,6)))
# # print (type({"one":1, "two":2, "three":3}))
# # print (type (2==2))
# from platform import python_compiler
#
# # ---Escape sequences characters----
# # \b => back space
# # print("Hello\bWorld") # will remove << o >>
# #
# # # \newline => escape new line + \
# # print ("Hello \
# # I love \
# # python")
# #
# # # Escape Back Slash
# # print ("I Love Back Slash \\")
# #
# # # Escape single quotes
# # print ('I Love Single Quotes \'Test\' ')
# #
# # # Escape Double Qoutes
# # print ("I Love Double Quotes \"Test\" ")
# #
# # # Line Feed << new line >>
# # print ("hello world\nSecond line ")
# #
# # # carriage Return
# # print ("123456\rAbcd")
# #
# # # Horizontal Tab
# # print ("Hello\tWorld")
# #
# # # \xhh => Character Hex Value
# # print ("\x4F")
#
# # ------------------------------------
# # ------concatenation------
# # ------------------------------------
# #  you cannot concatente string with number => type error
# # msg ="I Love"
# # lang ="python"
# #
# # print (msg +" "+lang)
# #
# # full = msg + " " + lang
# # print (full)
# #
# # a = "first \
# # second \
# # third"
# #
# # b = "A \
# # B \
# # C"
# # print (a+"\n"+b)
#
# # ==================
# # ====STRING====
# # ==================
# # mystring1 = '''first
# # second 'test'  "test"
# # third'''
# #
# # mystring2 = """first
# # second  "test"  'test'
# # third"""
# # print(mystring1)
# # print(mystring2)
#
# # =====================================
# # =====String Indexing & slicing=====
# #======================================
# #[1] All data in python is object
# #[2] Object contain Elements
# #[3] Every Element Has Its Own Index
# #[4] Python Has Zero Based Indexing ( Index Start From Zero )
# #[5] Use square Brackets To Access Element
# #[6] Enable Accessing Parts Of String , Tuple Or List
# #======================================
#
# # Indexing ( Access Single Item )
# # mystring = "I Love Python"
# # print(mystring[0]) #I
# # print(mystring[9]) #t
# #
# # print(mystring[-1]) #last character from the end
# # print(mystring[-2])
# #
# # # Slicing (Access Multiple sequence items)
# # # [Start:End] end not encluded
# # # [Start:End:Steps]
# # print(mystring[1:3])
# # print(mystring[8:10])
# # print(mystring[:6])
# #
# # print(mystring[::1])
# # print(mystring[::2])
# # print(mystring[::3])
# #
# # #=============================
# # #===STRINGS METHODS===
# # #=============================
# #
# # a = "I Love Python"
# # b = "     I Love Python     "
# # print(len(a))
# # print(len(b))
# #
# # # strip() ## remove spaces from left and right ##
# # # rstrip() ## remove spaces fron right ##
# # # lstrip() ## remove spaces from left ##
# #
# # print (b.strip())
# # print (b.rstrip())
# # print (b.lstrip())
# # print (len(a.lstrip()))
# #
# # a = "$#$#$#$#$#$#$#I Love Python#######"
# # print (a.strip("#"))
# # print (a.rstrip("$#"))
# # print (a.lstrip("#"))
# # print (len(a.lstrip("#")))
# #
# # # title ()
# #
# # b ="I Love 2d graphics and 3g Technology and Python"
# # print (b.title())
# #
# # # capitalize()
# # print (b.capitalize())
#
# # zfill
#
c , d , e , f = "1" , "11" , "111" , "1111"
print (c.zfill(4))
print (d.zfill(4))
print (e.zfill(4))
print (f.zfill(4))
# #
# # # upper()
# # g = "RawaN"
# # print (g.upper())
# # # lower()
# # print (g.lower())
# #
# # # split() rsplit()
# # a = "I Love Python and PHP"
# # print (a.split()) # Return in the form of list
# #
# # b = "I-Love-Python-and-PHP"
# # print (b.split("-"))
# #
# # c = "I-Love-Python-and-PHP"
# # print (c.split("-", 3))
# #
# # print (c.rsplit("-", 3))
# #
# # # center()
# # e = "Rawan"
# # print (e.center(9)) # spaces
# # print (e.center(9,"#"))
# # ####################################
# # # count()
# # f = "I Love Python and PHP because PHP is easy"
# # print (f.count("PHP")) #two PHP
# # print (f.count("PHP",0,25)) #only one PHP
# # #####################################
# # # swapcase()
# # g = "I Love Python"
# # h = "i lOVE pYTHON"
# # print (g.swapcase())
# # print (h.swapcase())
# #
# # # startswith()
# # i = "I Love Python"
# # print (i.startswith("I"))
# # print (i.startswith("s"))
# # print (i.startswith("P",7,12))
# # # endswith()
# #
# # j = "I Love Python"
# # print (j.endswith("n"))
# # print (j.endswith("e",2,6))
#
# ###########################################
#
# ####INDEX####
# # index(substring,start,end)
#
# # a = "I Love Python"
# # print (a.index("P")) #index 7
# # print (a.index("P",0,10))
# # print (a.index("P",0,5))  ### error
#
# # a = "I Love Python"
# # print (a.find("P")) #index 7
# # print (a.find("P",0,10))
# # print (a.find("P",0,5))
# #
# # # rjust(width , fill char) ljust()
# # c = "rawan"
# # print (c.rjust(10))
# # print (c.ljust(10,"#"))
# #
# # ######################################
# # # splitlines()
# # e = """First Line
# # second Line
# # Third Line"""
# # print (e)
# # print (e.splitlines())
# # f = "First Line\nSecond Line\nThird Line"
# # print (f.splitlines())
# #
# # #######################################
# # # expandtabs
# # g = "Hello\tWorld\tI\tLove\tPython"
# # print (g)
# # print (g.expandtabs(2))
# # #######################################
# # one = "I Love python and 3G"
# # print (one.istitle())
# # two = "I Love Python And 3G"
# # print (two.istitle())
# # #######################################
# # three = " "
# # four = ""
# # print (three.isspace())
# # print (four.isspace())
# #
# # ### islower()
# # seven = "osama_elzero"
# # eight = "Osama--Elzero"
# # nine = "OsamaElzero"
# #
# # ## isidentifier() ##### هل تنفع كاسم متغير ولا لأ #####
# #
# # print (seven.isidentifier())
# # print (eight.isidentifier())
# # print (nine.isidentifier())
# #
# # ### isalpha()
# # ### isalnum()
# #
# # x = "AaaaaBaaa"
# # y = "AaaaaBb112"
# # print (x.isalpha())
# # print (y.isalpha())
# # print (y.isalnum())
# ###################################
#
# # replace(Old value,New value, count)
# #
# # a = "Hello one two three one one"
# # print (a.replace("one","1"))
# #
# # # join(Iterable)
# # mylist = ["Rawan","Mohamed","Habib"]
# # print ("-".join(mylist))
# # ##########################################
#  string formating old way
name = "Rawan"
age = 19
rank = 10
print ("My Name is "+ name)
# print ("My Name is"+name+ "and my age is"+age) ## TYPE ERROR
print ("My Name is %s" % name) ## PLACE HOLDER
print ("My Name is %s and My Age is %s" % (name,age))
print ("My Name is %s and My Age is %d and My Rank is %f" % (name,age,rank))
# %s => string , %d => digit , %f => float

#control floating point number

myNumber = 10
print ("myNumber is %d" % myNumber)
print ("mynumber is %f" % myNumber)
print ("myNumber is %.2f" % myNumber)
#########################################
# SLICE STRING/ TRUNCATE STRING
myString = "Hello people of the Earth"
print ("Message is %.10s" % myString)
#########################################
#   string formating new way
#########################################
# {} => place holder
name = "Rawan"
age = 19
rank = 10
print ("My Name is {}".format(name))
print ("My Name is {}".format(name))
print ("My Name is {} and My Age is {:d}".format(name,age))
print ("My Name is {} and My Age is {} and My Rank is {}".format (name,age,rank))
print ("My age is : {:.2f}".format(age))

# # # TRANCATE STRING
# # mylongstring = "Hello people of the Earth"
# # print ("message is :{}".format(mylongstring))
# # print ("message is {:.16s}".format(mylongstring))
# #
# # # FORMATE MONEY
# # my_money = 500018997654320
# # print ("My Money In Bank Is : {:d}".format(my_money))
# # print ("My Money In Bank Is : {:_d}".format(my_money))
# # print ("My Money In Bank Is : {:,d}".format(my_money))
# # # print ("My Money In Bank Is : {:&d}".format(my_money)) # invalid format
# #
# ReArrange Items
a, b, c = "one", "two", "three"
print ("Hello {} {} {} ".format(a,b,c))
print ("Hello {1} {2} {0} ".format(a,b,c))  # index
x, y, z = 10, 20, 30
print ("Hello {1} {2} {0} ".format(x,y,z))
print ("Hello {1:d} {2:d} {0:d} ".format(x,y,z))
print ("Hello {1:d} {2:.2f} {0:.3f} ".format(x,y,z))
#####################################
# format in version 3.6+
#####################################
myname = "Rawan"
mayAge = 19
print (f"My Name is {myname} and My Age is {mayAge}")


###############################################################
# #                        NUMBERS
# ################################################################
#
# # INTEGERS
# # print (type(1))
# # print (type(100))
# # print (type(10))
# # print (type(-110))
# # # FLOAT
# # print (type(1.500))
# # print (type(-100.500))
# # # COMPLEX
# # myComplexNum = 4+7j
# # print (type (5+6j))
# # print ("Real part is :{}".format(myComplexNum.real))
# # print ("Imaginary part is :{}".format(myComplexNum.imag))
# #
# # # [1] you can convert from int to float or complex
# # # [2] you can convert from float to int or complex
# # # [3] you cannot convert complex to ANT TYPE
# #
# # print (100)
# # print (float (100))
# # print (complex (100))
# # print (10.50)
# # print (int (10.50))
# # print (complex (10.50))
# # print (10+9j)
# # # print (int (10+9j)) error
# # # ===================================
# # # Modulus
# # print (8%2)
# # print (9%2)
# # # Exponent
# # print (2**5) # 2 power 5
# # print (5**4) # 625
# # # Floor Division
# # print (100//20)
# # print (120//20)
# ########################################
# # ===== LIST ===========================
# ########################################
# # [1] LIST ITEMS ARE ENCLOSED IN SQUARE BRACKETS
# # [2] LIST ARE ORDERED , TO USE INDEX TO ACCESS ITEM
# # [3] LIST ARE MUTABLE => ADD, DELETE, EDIT
# # [4] LIST ITEMS IS NOT UNIQUE
# # [5] LIST CAN HAVE DIFFERENT DATA TYPES
# ########################################
#
# # myList = ["ONE", "TWO", "ONE" , 1, 100.6, True]
# # print (myList)
# # print (myList[0])
# # print (type(myList[-1]))
# # print (myList[1:4])
# # print (myList[::2])
# # # print (myList[11]) # IndexError out of range
# # myList[1]=18
# # print (myList)
# # myList[-1]= False
# # print (myList)
# # myList[0:3]=[] # delete the first three elements
# # myList[0:3]=["A","B","C"] # edit
# # print (myList)
# # ############################################
# # # ==== LIST METHODS====
# # ############################################
# # # append() add element to list
# # my_L = ["Rawan", "Yousif", "Omer", "Reem"]
# # Myold = ["Ahmed", "Mohammed"]
# # my_L.append("Marwa")
# # print (my_L)
# # my_L.append(Myold) # add list as one element to another list
# # print (my_L)
# # print (my_L[5])    #['Ahmed', 'Mohammed']
# # print (my_L[5][1]) # Mohammed
# #
# # # extend()
# #
# # a = [1,2,3]
# # b = ["a", "b", "c"]
# # c = ["Rawan", "reem"]
# # a.extend(b)
# # a.extend(c)
# # print (a)
# #
# # # remove()
# # x = [1,2,3,4,5, "osama", True , "osama" , "osama"]
# # x.remove("osama")
# # print (x)
# # # sort()
# # y = [1,2,100,120,-10, 17]
# # y.sort()
# # print (y)
# # y.sort(reverse=True)
# # print (y)
# # y.sort(reverse=False)
# # print (y)
#
# # reverse()
# z = [10,1,9,80,100]
# z.reverse()
# print (z)
#
#
#
#
#
#
