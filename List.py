# marks = [71,65,56,67,97,86]
# marks2 = [35.5, 35.6, 67.87, 87.78]

# print(marks)
# print(len(marks2))
# print(marks[1:3])

#-------------------------------------------------------------------

# student = ["Ashutosh", 23, 80.2]
# print(student)
# student[0] = "Don"
# print(student)

#-------------------------------------------------------------------

# adds one element at the end

# list1 = [1,2,3,4,5]
# list1.append(10)
# print(list1)

# print(list2.append())     # None

#-------------------------------------------------------------------

#sorts in ascending order

# list2 = [1,4,5,3,4,2]
# list2.sort()
# print(list2)

# print(list2.sort)       # <built-in method sort of list object at 0x0000020E5F84B6C0>
# print(list2.sort())     # None


#-------------------------------------------------------------------

#sorts in Descending order

# list3 = [1,4,5,3,4,2]
# list3.sort(reverse=True)
# print(list3)

#-------------------------------------------------------------------

#reverse list

# list4 = [1,4,5,3,4,2]
# list4.reverse()
# print(list4)

#-------------------------------------------------------------------

#inserrt element at index
# list.insert(idx, el)

# list5 = [1,2,3,4,5]
# list5.insert(2, 10)
# print(list5)

#-------------------------------------------------------------------

# movies = []
# num = int(input("Enter the number of movies : "))
# for i in range(num):
#     movies.append(input(f"Enter the {i+1} movie name : "))

# print(movies)

#-------------------------------------------------------------------

# List palindrome

list = ["racecar"]
list_copy = list.copy()

if(list==list_copy):
    print("Palindrome")
else:
    print("Not Palindrome")