a = []
b = int(input("Enter your starting number:"))
c = int(input("Enter your ending number:"))

for num in range(b, c+1):
    a.append(num)

print("All the numbers:", a)
n = len(a)
s = (n * (b+c))//2
print("Arithmetic Progression:", s)