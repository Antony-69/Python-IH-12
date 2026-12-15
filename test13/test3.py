a = [1, 5, 4, 9, 3, 2, 8, 6, 7, 0]
b = []
for i in a:
    if i < 4:
        b.append(i)
print(b)


#alt
b1 = [i for i in a if i < 4]
print(b1)