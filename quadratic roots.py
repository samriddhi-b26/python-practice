#find the quadratic roots
print("ax^2+bx+c")
a=int(input("enter a no.:"))
b=int(input("enter a no.:"))
c=int(input("enter a no.:"))
D=((b**2)-4ac)**0.5)
if D>0:
    print("roots are:",((-b+D)/2a),"and",((-b-D)/2a))
else:
    print("roots are imaginary")

