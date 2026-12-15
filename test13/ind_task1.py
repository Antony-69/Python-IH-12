tupple1 = (1, 2, 3, 4, 5)

def my_funk():
    a = tupple1[0]
    for i in tupple1:
        if i > a:
            a = i
    return a

print(my_funk())

a = [i for i in range(10) if i != my_funk()]
print(a)