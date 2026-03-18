print("1 to 50")
for i in range(1, 51):
    print(i, end=" ")
print("\n")

print("Even numbers (1-100):")
for i in range(1, 101):
    if i % 2 == 0:
        print(i, end=" ")
print("\n")

print("Odd numbers (1-100):")
for i in range(1, 101):
    if i % 2 != 0:
        print(i, end=" ")
print("\n")

print("Multiplication table of 7:")
for i in range(1, 11):
    print(f"7 x {i} = {7*i}")
print()

print("Sum of 1 to 100:")
total = 0
for i in range(1, 101):
    total += i
print(total, "\n")

print("Reverse 50 to 1:")
for i in range(50, 0, -1):
    print(i, end=" ")
print("\n")

count = 0
for i in range(1, 101):
    if i % 3 == 0:
        count += 1
print("Count divisible by 3:", count, "\n")

print("Squares (1-10):")
for i in range(1, 11):
    print(i*i, end=" ")
print("\n")

print("Cubes (1-10):")
for i in range(1, 11):
    print(i**3, end=" ")
print("\n")

n = int(input("Enter n: "))
for i in range(1, n+1):
    print(i, end=" ")
print("\n")

i = 1
print("1 to 20 using while:")
while i <= 20:
    print(i, end=" ")
    i += 1
print("\n")

num = int(input("Enter number for factorial: "))
fact = 1
i = 1
while i <= num:
    fact *= i
    i += 1
print("Factorial:", fact, "\n")

num = int(input("Enter number to reverse: "))
rev = 0
while num > 0:
    rev = rev*10 + num % 10
    num //= 10
print("Reversed number:", rev, "\n")

num = int(input("Enter number to count digits: "))
count = 0
while num > 0:
    num //= 10
    count += 1
print("Digit count:", count, "\n")

while True:
    user = input("Enter something (type 'stop' to end): ")
    if user.lower() == "stop":
        break



print("Pattern *:")
for i in range(1, 5):
    print("*" * i)

print("\nPattern numbers:")
for i in range(1, 5):
    for j in range(1, i+1):
        print(j, end="")
    print()

print("\nMultiplication tables (1-5):")
for i in range(1, 6):
    for j in range(1, 11):
        print(f"{i}x{j}={i*j}", end="  ")
    print()

print("\nA B C pattern:")
for i in range(3):
    print("A B C")

print("\n1 to 9 grid:")
num = 1
for i in range(3):
    for j in range(3):
        print(num, end=" ")
        num += 1
    print()



s = input("\nEnter a string: ")

print("Total characters:", len(s))

vowels = "aeiouAEIOU"
v_count = 0
c_count = 0

for ch in s:
    if ch.isalpha():
        if ch in vowels:
            v_count += 1
        else:
            c_count += 1

print("Vowels:", v_count)
print("Consonants:", c_count)

rev = ""
for ch in s:
    rev = ch + rev
print("Reversed string:", rev)

if s == rev:
    print("Palindrome")
else:
    print("Not Palindrome")


print("First 5 chars:", s[:5])
print("Last 3 chars:", s[-3:])
print("Reverse (slicing):", s[::-1])
print("Every 2nd char:", s[::2])
print("Without first & last:", s[1:-1])



lst = list(map(int, input("\nEnter 5 numbers: ").split()))

print("Sum:", sum(lst))
print("Max:", max(lst))
print("Min:", min(lst))
print("Count:", len(lst))

x = int(input("Enter element to check: "))
if x in lst:
    print("Exists")
else:
    print("Not exists")



lst.append(100)
lst.append(200)
lst.append(300)
print("After append:", lst)

lst.insert(1, 999)
print("After insert:", lst)

lst.remove(lst[0])
print("After remove:", lst)

# Reverse without .reverse()
rev_list = []
for i in range(len(lst)-1, -1, -1):
    rev_list.append(lst[i])
print("Reversed list:", rev_list)

# Sort without .sort() (simple bubble sort)
for i in range(len(lst)):
    for j in range(0, len(lst)-i-1):
        if lst[j] > lst[j+1]:
            lst[j], lst[j+1] = lst[j+1], lst[j]

print("Sorted list:", lst)