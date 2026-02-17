# print("Hello World")

# a = int(23)
# print("Age : ",a)
# print(type(a))

# b = 100
# print(type(b))

# a = 5
# b = 2

# print("A % B : " ,a%b)

# x = "10"
# y = int(x)

# print(type(x))
# print(type(y))


# d = True
# print(type(d))

# e = 4
# f = 2
# g = e**f
# print(g)

# A,B = 19,5
# print(A/B)



# name = input("Enter your Name : ")
# print("Hello ", name)

# age = int(input("Enter your age : "))
# print("Your Age : ", age)



# age = int(input("Enter your age: "))
# if(age>18):
#     print("You are eligible for vote.")
# elif(age==18):
#     print("you can give the vote but your name is not added so wait for it.")
# else:
#     print("You are not eligible for vote.")



#-------------------------------------------------------------------

#Conditional Statement

# food = input("Food : ")
# print("Your sweet : ", food) if food=="cake" or food =="jalebi" else print("Not sweet")


#-------------------------------------------------------------------

#Conditional Statement
#Clever if / Ternary Operator

# <var> = (false_val, true_val) [<condition>]

# age = int(input("Age : "))
# vote = ("You can give vote", "You can't give vote") [age < 18]
# print(vote)

# sal = float(input("salary : "))
# tax = sal*(0.1, 0.2) [sal > 50000]
# print("Your tax is ",tax)


#-------------------------------------------------------------------


# str1 = "This is a string. \nIt mainly use in creating a website."
# print(str1)

# print("Length of String : ",len(str1))

# print(str1[ -15: -1])


#-------------------------------------------------------------------


str1 = "i am a coder and developer, am good person"

print(" Sentence endswith : ",str1.endswith("son")) # returns true if string ends with substr

print("capitalize 1st character : ", str1.capitalize()) # caplitalizes 1st char

# str.replace(old, new)
print("replace word : ", str1.replace("good", "best")) # replaces all occurrence of old
print("replace character : ", str1.replace("o", "a"))

print("find word : ", str1.find("coder")) # returns 1st index of 1st occurrer
print("find character : ", str1.find("m"))

print("count word : " ,str1.count("o")) # counts the occurrence of substr
print("count character : " ,str1.count("am"))

print(str1)


