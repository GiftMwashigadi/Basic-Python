#Basic function
def myfunction():
    print("hello")
myfunction()
myfunction()   #calling a function

#function with parameters
def students(name, age, gender):
    print(f"student name is {name}")
    print(f"student age is {age}")
    print(f"student gender is {gender}")
students("Gift", "25", "Male")

#function with return value
def add_number(a,b):
    return a+b
result = add_number(3,9)
print(result)