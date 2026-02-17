#Part 01

#Question no 01
for i in range(1,11):
    print(i)

#Question no 02
for e in range(2,20,2):
    print(e)

#Question no 03
string = "Python"
for s in string:
    print(s)

#Question no 04
n = 5
while n >= 1:
    print(n)
    n -= 1

n = 1
while n<=5:
    print(n)
    n +=1

# Part 02
#Question no 01

#Function defiation
def print_hello():
    print("Hello python")

#Function calling
print_hello()

#Question no 02
def num(a):
    print(a)

num(5)

#Question no 03
def sum(a,b):
    print(a+b)

sum(4,5)

#Question no 04
def even_odd(num):
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")

even_odd(4)
even_odd(5)

def loop():
    for i in range(1,6):
     print(i)

loop()

#Part 03
#Question no 01
def table(num):
    for n in range(1,11):
        print(num, "*" , n , "=" , num*n)
    
table(5)