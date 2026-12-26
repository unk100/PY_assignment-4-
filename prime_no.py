import math
a = int(input("Enter the number from where you want to start printing prime number:"))
b = int(input("Enter the ending number, you want to print till that number:"))
print("\nHere is the prime numbers from", a, "till", b)
for num in range(a, b+1):
        for i in range(2, int(math.sqrt(num)) +1 ):
            if num % i == 0:
                break
        else:
            print(num)