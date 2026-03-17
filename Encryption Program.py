message = input("Enter message: ")

encrypted = ""

for char in message:
    encrypted += chr(ord(char) + 1)

print("Encrypted:", encrypted)
