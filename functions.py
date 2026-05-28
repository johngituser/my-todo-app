FILEPATH = "todos.txt"

# filepath is a reference, or a pointer, to FILEPATH
def get_todos(filepath = FILEPATH): # now, filepath with value "todos.txt" becomes a default argument, "todos.txt" becomes the default file
    # Opening the todos.txt file in read mode.
    with open(filepath, "r") as file:
        todos = file.readlines()
    return todos

def write_todos(todos_arg, filepath = FILEPATH): # this function is more of procedure, so nothing must be returned
    # Finally writing the todos in todos.txt file
    with open(filepath, "w") as file:
        file.writelines(todos_arg)


# This code block ensures that codes under, if __name__ == "__main__":
# are only executable in this file.
if __name__ == "__main__":
    print("Here are your current tasks: ")
    print(get_todos())