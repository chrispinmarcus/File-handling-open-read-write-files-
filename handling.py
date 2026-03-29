txt_data = "I like pizza"
file_path = "c:/Users/HP/Desktop/output.txt"

try:
    with open(file_path, "w") as file:
        file.write(txt_data)
    print(f"File '{file_path}' created successfully")
except Exception as e:
    print(f"Error: {e}")
