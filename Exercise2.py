# Q1
# names=["mohammad","ali","ahmad","reza","keyvan"]
# longest_name= max(names,key=len)
# print(longest_name)

# names = ["ali","ahmad","reza","mohammad","keyvan"]

# result = names[0]
# for name in names:
#     if len(name)>len(result) :
#         result = name
# print(result)


# Q2
# a = [2,5,7]
# b = [3,6,4]
# SumA = sum(a)
# SumB = sum(b)
# if SumA > SumB:
#     answer = a[::-1]
# else:
#     answer = b[::-1]

# print("reverse list:", answer)


# Q3
# my_list=[3,2,3]
# # B=my_list[::-1]

# B = my_list.copy().reverse()
# # B.reverse()
# if my_list==B:
#     print("drost")
# else:
#     print("ghalat")    


# Q4
# scores = [18, 14, 19, 17, 20, 13]

# scores.remove(max(scores))
# scores.remove(min(scores))

# average = sum(scores) / len(scores)
# print("new list", scores)
# print("ave scores:",average)


# grades = [18,14,19,17,20,13]

# grades.pop(grades.index(max(grades)))
# grades.pop(grades.index(min(grades)))
# print(grades)

# average = sum(grades) / len(grades)
# print(average)

# Q5

# a = input("please enter a letter: ").lower()
# if a=="a" or a=="e" or a=="u" or a=="i" or a=="o":
#     print("vowel sound")
# else:
#     print("not-vowel")


# a = input("please enter a letter: ").lower()
# h = ["a", "e", "i", "o", "u"]
# if a in h:
#     print("true")
# else:
#     print("false")


# a = input("please enter a letter: ").lower()
# h = "aeiou"
# if a in h:
#     print("true")
# else:
#     print("false")

# Q6
# allowed_names = ["amir", "ali", "ahmad", "reza"] 
# passwords = ["guest","temp"]

# name = input("enter your name:").lower()
# card = input("do you have card(yes/no):").lower()
# password = input("enter password:").lower()

# is_valid_name = name in allowed_names
# is_valid_card = card == "yes"
# is_valid_password = password in passwords

# if is_valid_name and is_valid_card and is_valid_password:
#     print("allowed")
# else:
#     print("not allowed")

# Q7
# major = input("enter your major:")
# average = float(input("enter your score "))

# if (major == "Medicine" or major == "Engineering") and average > 18:
#     print("perfesional")

# elif major == "Literature" and average > 16:
#     print("cultural")

# else:
#     print("free")


# Q8
# email = input("Enter your email: ")
# password = input("Enter your password: ")
# username = input("Enter your username: ")
# blocked_users = ["lily","ali"]
# if "@" not in email:
#     print("Invalid email")

# elif len(password) < 6:
#     print("Password must be at least 6 characters")

# elif username in blocked_users:
#     print("Username is blocked")

# else:
#     print("successful")

block_user = ["bot", "hacker"]
email = input("please enter eamil: ")
user_name = input("please enter name: ")
password = input("please enter password: ")
errors = []
if "@" not in email:
    errors.append("invalid email")

if len(password) < 6:
    errors.append("password is short")

if user_name in block_user:
    errors.append("username bloced")

if len(errors) == 0:
    print("registr")
else:
    for error in errors:
        print(error)
