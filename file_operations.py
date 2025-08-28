
filename = input("Enter a filename: ")

try:
  
    with open(filename, 'r') as file:
        content = file.read()

    
    new_filename = "modified_" + filename
    with open(new_filename, 'w') as file:
        file.write(content.upper())
    
    print(f"File has been modified and saved as {new_filename}")

except FileNotFoundError:
    print("Error: File not found")
except:
    print("Error: Could not read the file")