def intro(name):

    print('hello , goodmorning! I am ,' name)

    user_name =  input('Enter your name :')

    intro(name)













def recur_factorial(n):
    if n == 1:
    else:
        return n * recur_factorial(n - 1)

    num - int(input('Enter a number :'))

    #check if the num is negative
    if num < 0:
        print('Sorry , factorial doesnot exist for negative numbers ')

    elif num -- 0:
            print('thefactorial of 0 is 1')

    else:
         print('the factorial of ', num, 'is', recur_factorial(num))




#Program make a simple calculator

#this function adss two numbers
def add(x,y):
     return x + y


#this function subtracts to numbers
def subtract(x,y):
     return x - y

#ths function multiplies two numbers
def multiply(x,y):
     return x * y

#this function divides two numbers
def divide(x,y):
     return x/y


num1 = int(inpu('enter num 1'))
num2 = int(input(enter num 2))

print('sum :', add(num1, num2))
print('difference :', subtract(num1, num2))
print('product :', multiply(num1, num2))
print('quotient : ', divide(num1, num2))