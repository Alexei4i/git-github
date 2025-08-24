# Ask the user for a filename and handle errors if it doesn’t exist or can’t be read

filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as f:
        content = f.read()
except FileNotFoundError:
    print(f"Error: '{filename}' does not exist.")
finally:
    print("Finished attempting to read the file.")

word_count = len(content.split())
upper_content = content.upper()

with open("output.txt", "w") as f:
    f.write(upper_content)
    f.write(f"\nWORD COUNT: {word_count}\n")

print("output.txt has been created")