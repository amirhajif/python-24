# number = int(input("please enter number: "))
# if number == 0:
#     print("zero")
# elif number == 1:
#     print("one")
# elif number == 2:
#     print("two")
# elif number == 3:
#     print("three")
# elif number == 4:
#     print("four")
# elif number == 5:
#     print("five")
# elif number == 6:
#     print("six")
# elif number == 7:
#     print("seven")
# elif number == 8:
#     print("eight")
# elif number == 9:
#     print("nine")
# else:
#     print("invalid input")


# guests = ["farhan","norozi","amir","ali","ghorbani"]

# for guest in guests:
#     print(f"welcome mr/mrs {guest} in to class")
    

# numbers = [1,2,3,4,5,6,7,8]
# for number in numbers:
#     if number%2==0:
#         print(f"{number} ---> even") 
#     else:
#         print(f"{number} ---> odd")
        
# numbers = [-1,-2,10,12,9,0,0,8]

# for number in numbers:
#     if number>0:
#         print(f"{number} ---> positive")
#     elif number == 0:
#         print(f"{number} ---> zero")
#     else:
#         print(f"{number} ---> negative")
        
# numbers = [1,12,3,9]
# sum=0
# for number in numbers:
#     sum = sum + number
    
# print(sum)

# tedad nomarat ghaboli
# scores = [10,9,20,12,7,6]
# counter = 0
# for score in scores:
#     if score>=10:
#         # counter = counter + 1
#         counter += 1

# print(counter)


# tedad adad haye zoj + tedad adad haye fard
numbers = [1,12,3,9]
even_counter = 0
odd_counter = 0
for number in numbers:
    if number%2==0:
        even_counter += 1
    else:
        odd_counter += 1

print(f"even count: {even_counter}")
print(f"odd count: {odd_counter}")
