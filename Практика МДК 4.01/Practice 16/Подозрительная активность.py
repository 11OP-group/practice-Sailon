a = input("Ввод 1: ").split()
b = input("Ввод 2: ").split()
c = input("Ввод 3: ").split()

vse = set(a + b + c)
obshie = set(a) & set(b) & set(c)

d = list(vse - obshie)
d.sort()

print("Вывод: ",*d)