# Read from the original file
with open("input.txt", "r") as infile:
    content = infile.read()

# Modify the content (example: convert everything to uppercase)
modified_content = content.upper()

# Write to a new file
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("File has been read and modified file created successfully!")
