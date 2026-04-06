# 1 Write a program that asks the user for their name and age,

# Taking input
name = input("Enter your name: ")
age = input("Enter your age: ")

# Output
print("Welcome", name, "your age is", age)

#2 Take two numbers as input from the user and print their.sum,difference,product,and quotient


fst =int(input("enter your first number :"))
snd =int(input("enter your second number :"))

print("sum =",fst+snd)



#Q3 Ask the user to enter two integers and one float.Convert them all to floats and print their average.

a =int(input("enter your first number :"))
b =int(input("enter your second number :"))
c =float(input("enter your float number :"))

a = float(a)
b = float(b)

avg = (a + b + c)/3

print("your average is:", avg)

#Q4 Theuserentersastringcontaininganumber(e.g.,).Convertitto:"45"•aninteger•afloat•astringagainPrintallthreevalueswiththeirtypes.

num_str= input("enter a number ")

num_int = int(num_str)
num_float= float(num_str)
num_string = str(num_str)

print("integer",num_int,"type:",(num_int))
print("float",num_float,"type:",(num_float))
print("string",num_str,"type:",(num_str))


#Q5 evaluate the equation

x = 10 + 3 * 2 ** 2
print(x)


#Q6 Write a program to swap value softwo number sentered by the user.


a = int(input("enter first number : "))
b = int(input("enter second number : "))

a,b = b,a

print("print after swaping")
print('a=',a)
print('b=',b)


#Q7 terprature in Celsius into Fahrenhei

num_str = input("enter temprature in celsius ")

num_float=float(num_str)

fahr= num_float*(9/5)+32

print("temprature in fahrenhei is:", fahr)

#Q8 Taketheradius(r)asuserinputandprintthearea

r= float(input("enter the radus of the circle :"))
pi= 3.14

area = (pi * (r**2)) 
print("the area of the circle is ", area)


#Q9 simple interest


p=float(input("enter the principle : "))
r=float(input("enter the rate : "))
t=float(input("enter the time : "))

SI=(p + r + t)/100


print("simple inetrest is :",  SI)

#Q10 
num = float(input("Enter a decimal number: "))

integer_part = int(num)
fractional_part = num - integer_part

print("Integer part:", integer_part)
print("Fractional part:", fractional_part)
