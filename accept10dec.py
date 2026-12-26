
print("Enter 10 decimal numbers:")
a = []
for i in range(1, 11):
    num = int(input("-"))
    a.append(num)

print("Sum:", sum(a))
print("Average:", sum(a)/len(a))
print("Min:", min(a), "Max:", max(a))