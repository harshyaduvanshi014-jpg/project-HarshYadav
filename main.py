# print("hello world")






# #sort
# list1=[2,1,4,3,6,7,9,0]
# list1.sort()
# print(list1)

# list=[9,2,6,4,0]
# list.sort(reverse=True)
# print(list)




# print("hii")


# print("hii")





# #if else

# age=18

# if age>=18:
#     print("you are adult")
# else:
#     print("you are not adult")



# #if elif else
# age=18

# if age>18:
#     print("you are adult")

# elif age==18:
#     print("you are teen")

# else :
#     print("you are not adult")




# age=18



# if age>18:
#     print("you are adult")

# elif age==18:
#     print("you are teen")

# else :
#     print("you are not adult")




#     #




# #nested if

# x=15
# if x>10:
#     print("x is greater than 10")
#     if x>20:
#         print("x is greater than 20")
#     else:
#         print("x is not greater than 20")


# # nested if

# x=9
# if x%2 == 0:
#     print("x is even number")
# else:
#     print("x is odd number")




# #eligible

# age=16
# if x <= 18:
#     print("not eligible ")
# else:
#     print("eligible")

#loop

# word="python"

# for letter in word:
#     print(letter)


# # range
# for i in range(5):
#     print(i)



# range 
# for i in range(1,15,3):
#     print(i)



#nested for loops

# for i in range(1,4):
#  for j in range(1,3):
#     print(f"i={i},j={j}")


# for i in range(1,6):
#     if i==4:
#         break
#     print(i)


#else for loop
# for i in range(1,4):
#   print(i)
# else:
#     print ("loop is finished")





# for i in range(1,21):
#     print(i)


# for i in range(2,30,2): 
#     print(i)






# for i in range(1):
#  for j in range(1):
#   for k in range(1):
#     print(f"i={i},j={j},k={k}")




# def greet():
#     print("hi")


# greet() #callingthe function





#function

# def greet(name):
#     print(f"hello,{name}")

# greet("alice")
# greet("bob")   




# def add(a,b):
#     return a+b

# result= add(5,3)
# print(result)

# def greet(name="students"):
#     print(f"hello,{name}!")
# greet()
# greet("allice")





# x=10 

# def _my_func():
#     y=5
#     print(x,y)

# _my_func()

# print(x)
# # print(y)






# def greet():
#     print("Hello!")

# greet()


# def add(a,b):
#     return a+b

# result= add(4,6)
# print(result)



# #class
# class car:
#     def __init__(self,brand,color):
#         self.brand=brand 
#         self.color=color

#     def drive(self):
#         print(f"{self.color} {self.brand} is driving 🚗💨")

# car1 = car("BMW","Black")
# car2 = car("Defender","white")


# car1.drive()
# car2.drive()



#array

# import array 


# numbers=array.array("i",[1,2,3,4,5,6,7,8,9,0])
# print(numbers)


# from numpy import random

# x=random.randint(100)
# print(x)
# print(type(x))

# x=random.rand()
# print(x)

# print(type(x))

# from numpy import random

# x=random.randint(100,size=(5))

# print(x)




# from numpy import random
# x=random.randint(100,size=(3,5))
# print(x)


# from numpy import random
# x=random.randint(100,size=(2,3,5))
# print(x)


# from numpy import random
# x=random.randint(100,size=(2,2,3,5))
# print(x)


#  from numpy import random 
# x=random.choice([1,4,0,5])

# print(x)




#pandas

# import pandas as pd

# data=[10,20,30,40]
# s=pd.Series(data)

# print(s)



# import pandas as pd

# data={
#     "Name":["Allice","Bob","Charlie","David"],
#     "Age":[24,27,22,32],
#     "city":["Delhi","Mumbai","Chennai","Kolkata"]
# }

# df=pd.DataFrame(data)

# print(df)



# import numpy as np

# arr=np.array([1,2,3,4,5])
# s=pd.Series(arr)
# print(s)





# data={"Math":90,"Science":85,"English":78}
# s=pd.Series(data)
# print(s)





# import pandas as pd
# df = pd.read_csv("")
# print(df.head())