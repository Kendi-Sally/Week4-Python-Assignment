# Ask user for a filename
filename = input("Enter the filename to read (e.g., input.txt): ")

try:
    # Try to open the file for reading
    with open(filename, "r") as infile:
        content = infile.read()
        print("\nOriginal file content:\n")
        print(content)

    # Modify the content (example: convert text to uppercase)
    modified_content = content.upper()

    # Write the modified content into a new file
    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("\n✅ Modified content has been saved to 'output.txt'")

except FileNotFoundError:
    print("❌ Error: The file was not found.")
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")