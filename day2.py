# age=int(input("Enter your age= "))
# if age>=18:
#     print("you are eligible to vote")
# else:
#     print("you are not eligible to vote")
# #list1 is calles iterable 
# list1=[1,2,3,4,5,6,7,8]
# for list in list1:
#     print(f"The items in list is:{list}")
    
# i=0
# while i<5:
#     print("hello")
#     i=i+1


marks=int(input("Enter your marks= "))

if 70<=marks<80:
    print("You got B+")
elif 80<=marks<90:
    print("You got A-")
elif 90<=marks<100:
    print("You got A")
elif marks==100:
    print("You got A+")
else:
    print("Your marks is not defined")
    
yourname=input("Enter your name")
for i in range(5):
    print("hello",yourname)