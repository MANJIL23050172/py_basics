a = "String space"

print(a.lower())
print(a.upper())
print(a.count('i'))

print(a.split())
print(a.split('g'))

#list
a=["a","c","b","d"]

a.append("e")
print(f"append:{a}")

a.sort()
print(f"sort: {a}")

a.reverse()
print(f"reverse: {a}")

b = a.index('a')
print(f"Index: {b}")