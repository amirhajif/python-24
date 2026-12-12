# money = 1_000_000
# print(money)

# multiple assignment
# name = "amir"
# age =26
# work = "teacher"

# name,age,work = "amir",26,"teacher"

# LIST
# []

# scores = [20,12,9,18,17,2,0,20]

# print(scores)
# print(type(scores))
# print(scores[3])

# names = ["amir","alii","reza","ahmad"]
# print(names[2][2])

# update
# names[1] = "ali"

# name = input("please enter name: ")
# append
# names.append(name)
# print(names)

# names.append("arsham")
# print(names)

# insert
# names.insert(1,"mohammad")
# print(names)

# del
# del names[1]
# print(names)

# pop
# deleted_name = names.pop(1)
# print(deleted_name)
# print(names)

# deleted_name = names.pop()
# print(deleted_name)
# print(names)


# names = ["amir","alii","reza","ahmad"]
# scores = [10,19,20,18,5]
# sort 

# scores.sort(reverse=True)
# print(scores)

# names.sort()
# print(names)

# sorted
# sorted_names = sorted(names)
# print(sorted_names)
# print(names)


# names.reverse()
# print(names)

# reversed_names = list(reversed(names))
# print(reversed_names)
# print(names)

# len --> length
# print(len(names))

# name = "amir hossein"
# print(len(name))

# print(max(scores))
# print(min(scores))
# print(sum(scores))

# print(sum(scores)/len(scores))

# a=10
# b=a

# a=12

# print(a)
# print(b)

# cars = ["benz","prado","bmw"]
# carsale_cars = cars

# cars.append("prado")
# carsale_cars.append("land crusier")

# print(cars)
# print(carsale_cars)


# cars = ["benz","prado","bmw"]
# carsale_cars = cars[:]
# # carsale_cars = cars.copy()

# cars.append("prado")
# carsale_cars.append("land crusier")

# print(cars)
# print(carsale_cars)

# Condition
# score = int(input("please enter score: "))
# if score >= 10:
#     print("pass")
# else:
#     print("fail")

# username = input("please enter username: ")
# if username == "admin":
#     print("login")
# else:
#     print("invalid-password")
    
    

# username = input("please enter username: ")
# if username != "admin":
#     print("invalid-password")
# else:
#     print("login")


# username = input("please enter username: ")
# password = input("please enter password: ")
# if username=="admin" and password=="admin":
#     print("login")
# else:
#     print("invalid")
    
    
# matht_score = int(input("please enter math score: "))
# physic_score = int(input("please enter physic score: "))

# if matht_score>=10 or physic_score>=10:
#     print("pass")
# else:
#     print("fail")

# number = int(input("please enter number: "))

# if number>0:
#     print("positive")
# elif number==0:
#     print("zero")
# else:
#     print("negative")


# usernames = ["amir","farhan","ali","reza"]
# username = input("please enter username: ")
# # in

# if username in usernames:
#     print("username already exist")
# else:
#     usernames.append(username)
    
    
# users = []
# # if len(users) == 0:
# #     print("empty")
# # else:
# #     print("not-empty")

# if users:
#     print("not-empty")
# else:
#     print("empty")


seasson = int(input("please enter seasson: "))
if seasson==1:
    print("bahar")
elif seasson==2:
    print("tabestan")
elif seasson==3:
    print("paiiz")
elif seasson==4:
    print("zemestan")
else:
    print("invalid-input")
