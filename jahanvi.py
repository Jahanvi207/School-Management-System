print("hi")
list1 = [7, 6, 4, [4, 5],"apple"]
print(list1)
dict1 = {"name":"sakashi"}
print(dict1)
a = True
print("the type of a is",type(a))
print( 7+9)
print(5*2)
print(5**2)
print(10-5)
print(8//3)
print(15%6)
m = 10
n = 2
ans1 = m/n
print (ans1)
ans2 = m*n
print(ans2)
ans3= m+n
print(ans3)
ans4 = m-n
print(ans4)
ans5 = m**n
print(ans5)
for row in range(5):
    for col in range(7):
        if row%2 != 0:
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()