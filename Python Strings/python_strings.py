# A String is a sequence of characters enclosed in quotes.
name = "Harshith"
city = "Hyderabad"
print(name)
print(city)

# 1.Accessing Characters

s = "python"
print(s[0])
print(s[3])
print(s[-1])
print(s[-2])
# Note: python indexing starts from 0, just like java

# 2. String Slicing

# Slicing means extracting a part of the string
# syntax: string[start:end]
s = "python"
print(s[0:3])
print(s[1:4])
print(s[2:5])
print(s[3:6])

print(s[::1])  # Forward, jump 1 position
print(s[::2])  # Forward, jump 2 positions
print(s[::3])  # Forward, jump 3 positions
print(s[::4])  # Forward, jump 4 positions

print(s[::-1]) # Backward, jump 1 position
print(s[::-2]) # Backward, jump 2 positions
print(s[::-3]) # Backward, jump 3 positions
print(s[::-4]) # Backward, jump 4 positions

# 3. Traversing a String Using Loops

# Method 1: Using for loop
s = "Harshith"
for i in s:
    print(i, end="")

print() # Moves the cursor to a new line

# Method 2: Using index
s = "Varma"
for i in range(len(s)):
    print(s[i], end="")

print()

# Method 3: Using while loop
s = "Penmetsa"
i = 0;
while(i < len(s)):
    print(s[i], end="")
    i += 1

print()

# 4. Checking Characters

s = "Hello123"
print(s.isalnum())
print(s.isalpha())
print(s.isdigit())
print(s.isupper())
print(s.islower())

# 5. String Concatenation

# Joins strings together
a = "Hello"
b = "World"
c = a + " " + b
print(c)

# 6. Python strings are immutable. this means you cannot directly change an individual character

s = "hello"
# Invalid
# s[0] = "H"

# Valid
s = "H" + s[1:]

print(s)  # Hello