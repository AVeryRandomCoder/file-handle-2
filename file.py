with open("data.txt", "r") as file:
    content = file.read()
    print(content)

with open("data.txt", "w") as file:
    file.write("Hello, this is new content!\n")

with open("data.txt", "a") as file:
    file.write("This line is added at the end.\n")

with open("data.txt", "r") as file:
    for line in file:
        print(line.strip())
