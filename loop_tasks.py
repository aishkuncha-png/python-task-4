# 1. Print numbers from 1 to 100
for i in range(1, 101):
    print(i)

# 2. Countdown using while loop
count = 5
while count > 0:
    print("Countdown:", count)
    count -= 1
print("Time's up!")

# 3. Break and Continue
for i in range(1, 11):
    if i == 5:
        continue
    if i == 8:
        break
    print(i)

# 4. Iterate over a string
word = "Python"
for char in word:
    print(char)

# 5. Multiplication table
num = 5
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

# 6. Range with step
for i in range(0, 21, 2):
    print(i)

# 7. Loop with condition
for i in range(1, 21):
    if i % 2 == 0:
        print(i, "is even")

# 8. Real-world example
attempts = 3
while attempts > 0:
    print("Attempts left:", attempts)
    attempts -= 1
print("Account locked!")
