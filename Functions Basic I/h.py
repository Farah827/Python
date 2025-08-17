#1
#Prediction  : 5
def a():
    return 5
print(a()) 

#2
#Prediction: 10
def a():
    return 5
print(a() + a())

#3
#Prediction: 5 (it will not reach the seconed return)
def a():
    return 5
    return 10
print(a())

#4
#Prediction: 5 (code after return won't run)
def a():
    return 5
    print(10)
print(a())

#5
#Prediction: 5
def a():
    print(5)
x = a()
print(x)

#6
#Prediction: Error (there is no return inside the function)
def a(b, c):
    print(b + c)
print(a(1, 2) + a(2, 3)) 

#7
#Prediction: "2"+"5" = "25"
def a(b, c):
    return str(b) + str(c)
print(a(2, 5))

#8 
#Prediction: 10
def a():
    b = 100
    print(b)
    if b < 10:
        return 5
    else:
        return 10
    return 7
print(a())

#9
def a(b, c):
    if b < c:
        return 7
    else:
        return 14
    return 3
print(a(2, 3)) # 7
print(a(5, 3)) # 14
print(a(2, 3) + a(5, 3)) # 21 (7+14)

#10
def a(b, c):
    return b + c
    return 10
print(a(3, 5)) # 8 (3+5)

#11
b = 500
print(b) #500
def a():
    b = 300
    print(b) #300
print(b)     #500
a() #300 (print 300 inside the function because there is no return)
print(b) #500

#12
b = 500
print(b) #500
def a():
    b = 300 
    print(b) #300 
    return b #300
print(b) #500
a() #300
print(b) #500

#13
b = 500
print(b) #500
def a():
    b = 300
    print(b) #300
    return b # return 300
print(b) #500
b = a() #300
print(b) #300

#14
def a():
    print(1) #1
    b() #return nothing
    print(2) #2
def b():
    print(3) #3
a() #return nothing 

#15
def a():
    print(1) #1
    x = b()
    print(x) #5
    return 10 #return 10
def b():
    print(3) #3
    return 5 # return 5
y = a() # y=10
print(y) #10