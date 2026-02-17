# dict = {
#     "name" : "Ashutosh Kumar",
#     "cgpa" : 8.6,
#     "marks" : (57,65,60,78.97),
#     "age" : 23
# }

# print(dict)
# dict["Location"] = "Noida"
# print(dict)

# dict["name"] = "Don"
# print(dict)

#-------------------------------------------------------------------

# null_dict = {}
# null_dict["Name"] = "Ashutosh"
# print(null_dict)

#-------------------------------------------------------------------


student = {
    "name" : "Ashutosh Kumar",
    "cgpa" : 8.6,
    "marks" : (57,65,60,78.97),
    "age" : 23
}

# # myDict.keys()         # returns all keys
# print("All keys : ", student.keys())                    # returns all keys
# print("All keys in lists : ",list(student.keys()))     # returns all keys in List


# # myDict.value()         # returns all value
# print("All values : ",student.values())


# # myDict.items()         # returns all (key, val) pairs as tuples
# print("All items : ",student.items())


print(student["name2"])          # Error
print(student.get("name2"))      # no error -> None





