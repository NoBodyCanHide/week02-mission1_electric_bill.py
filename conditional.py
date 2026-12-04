# cha er dokan

#bill_amount = int(input("cha er bill koto hoilo? "))

#if bill_amount>100:
 #   print(f"tumi 10 taka discunt pabe, tomar bill holo = {bill_amount-10}")
#else:
 #   print(f"tumi kono discunt pabe na, tomar bill holo = {bill_amount}")

#if bill_amount>100:
    #print("tumi 10 taka discunt pabe.")
    #print(f" tomar bill holo: {bill_amount-10}")
#else:
    #print("tumi kono discunt pabe na.")
    #print(f" tomar bill holo: {bill_amount}")
    
# if elif function

#bill_amount = int(input("cha er bill koto hoilo? "))
#if bill_amount>200:
 #   print(f"tumi 20 taka discount pele, tomar bill {bill_amount-20}")
#elif bill_amount>100:
 #   print(f"tumi 10 taka discount pele, tomar bill {bill_amount-10}")
#else:
 #   print(f"tumi discount paoni, tomar bill {bill_amount}")


# if elif and function

#bill_amount = int(input("cha er bill koto hoilo? "))
#cha = input("Cha khecho: Y or N: ")
#cha_done = False
#if cha == "Y":
 #   cha_done = True

#if bill_amount >= 200 and cha_done:
 #   print(f"tumi 20 taka discount pele. tomar bill: {bill_amount-20}")
#elif bill_amount>= 100 and cha_done:
 #   print(f"tumi 10 taka discount pele. tomar bill: {bill_amount-10}")
#else:
 #   print(f"tumi kono discount paoni, Aro kena kata koro. tomar bill: {bill_amount}")

# if elif and or function

#bill_amount = int(input("cha er bill koto hoilo? "))
#cha = input("Cha khecho: Y or N: ")
#cha_done = False
#if cha == "Y" or cha == "y":
#   cha_done = True

#if bill_amount >= 200 and cha_done:
  #  print(f"tumi 20 taka discount pele. tomar bill: {bill_amount-20}")
#elif bill_amount>= 100 and cha_done:
 #   print(f"tumi 10 taka discount pele. tomar bill: {bill_amount-10}")
#else:
  #  print(f"tumi kono discount paoni, Aro kena kata koro. tomar bill: {bill_amount}")

# class task

# if elif and or function

#bill = int(input("Total Bill Amount: "))

#student = input("Student? Y or N: ")

#if student == "Y" or student == "y":
 #   study = bill - 5
#else:
#    study = bill

# if bill >= 500 and study:
#    print(f"discunt = 50 taka, student hole aro 5 taka char. Bill: {study-50}")
# elif bill >= 400 and study:
#    print(f"discunt = 40 taka, student hole aro 5 taka char. Bill: {study-40}")
# elif bill >= 300 and study:
#    print(f"discunt = 30 taka, student hole aro 5 taka char. Bill: {study-30}")
# elif bill >= 200 and study:
#    print(f"discunt = 20 taka, student hole aro 5 taka char. Bill: {study-20}")
# elif bill >= 100 and study:
#    print(f"discunt = 10 taka, student hole aro 5 taka char. Bill: {study-10}")
# else:
#    print(f"No discount, Dear. Bill: {study}")

# for loop

# customer = ["salam","kalam","rohim","dali"]

# print(f"{customer[3]} valo ache")

# customer = ["salam","kalam","rohim","dali"]

# for n in customer:
#     print(f"{n} valo ache")

# for cup in range(10):
#     print(cup)

# for cup in range(2,11):
#     print(cup)

# for cup in range(1,12,4):
#     print(cup)

# while loop

# cha = 4
# while cha > 0:
#     print("cha ache diye dao")
#     cha = cha - 1
# print("cha nai")

# cha =4
# while cha>0:
#     print("cha ache diye dao")
#     if cha == 2:
#         break
#     cha = cha-1
# print("cha r 2 cup ache")
# print("cha nai")

# cha =10
# while cha>0:
#     if cha == 5:
#         break
#     print("cha ache diye dao")
#     cha = cha-1
# print("cha r 2 cup ache")
# print("cha nai")

# cha = 10
# while cha>0:
#     if cha == 5:
#         break
#     cha = cha-1
# print("cha ache diye dao")
# print("cha r 2 cup ache")
# print("cha nai")

# list comprehension
# new = [5,6,4,9]
# new1= [n+2 for n in new]
# print(new1)

list = [1,2,3,4,5]
listr = [l*2 for l in list]
print(listr)
