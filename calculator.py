x = float(input("enter first number : "))
y = float(input("enter second number : "))

a =("a : Addition")
print(a)
b = ("b : Subraction")
print(b)
c = ("c : multiplication")
print(c)
d = ("d : Division")
print(d)

z = input("(a/b/c/d) :  ")

if z =="a":
    print(x+y)
elif z == "b":
    print(x-y)
elif z=="c":
    print(x*y)
elif z == "d":
    print(x/y)
else:
    print("Invalid output")
