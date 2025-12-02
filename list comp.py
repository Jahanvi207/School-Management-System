nums = [1, 2, 3, 4, 5]
str1 = ["intro", "to", "list", "comps"]
s = [ i*3 for i in nums]
print("result:", s)

t = [i.upper() for i in str1]
print("Uppercase:", t)


def timesFive(num):
    return num*5 
n = [timesFive(i) for i in nums]
print("result with func:", n)


dicts = [{"name":"John"}, {"name":"Matt"}]
res2 = [ i["name"] + " python" for i in dicts]
print("list in dict:", res2)