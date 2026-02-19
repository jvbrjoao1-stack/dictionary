l = list(range(100))
#print(l)
l =[]
for num in range(100):
    if "3" in str(num):
        l.append(num)
print(l)

l = [num for num in range(100) if "3" in str (num)]
print(l)
