import pathlib
import sys

import colorama

colorama.init(autoreset=True)

# ARGUMENT VALIDATION
# If the second argument is missing, exit the program
if len(sys.argv) != 2:
    print(colorama.Fore.RED + "Usage: python3 module6_task3.py <path_to_file>")
    sys.exit(1)

user_input_dirpath = pathlib.Path(sys.argv[1])
if not user_input_dirpath.is_dir():
    print(
        colorama.Fore.RED
        + f"Error: The directory '{user_input_dirpath}' does not exist."
    )
    sys.exit(1)


# PRINT TREE LOGIC
CONNECTOR_I = "┃"
CONNECTOR_T = "┣"
CONNECTOR_L = "┗"
CONNECTOR_BLANK = " "


def print_tree(dirpath: pathlib.Path, prefix: str = " ") -> None:
    """
    Prints a file tree by a given path, e.g.:
    ```
    📦 dir1/
     ┣ 📜 aa.py
     ┣ 📂 dir2/
     ┃ ┗ 📂 dir3/
     ┃   ⬆️ Permission Denied
     ┗ 📂 dir4/
       ┣ 📜 b.py
       ┗ 📜 a.py
    ```

    Args:
        dirpath (pathlib.Path): The directory path to print the tree from.
        prefix (str): The prefix for the current level of the tree.
    """
    try:
        current_dir_list = list(dirpath.iterdir())
    except PermissionError:
        # Two spaces is intended to align with other files/folders
        print(f"{prefix}⬆️  {colorama.Fore.RED}Permission Denied")
        return

    current_dir_list_len = len(current_dir_list)

    for index, path_obj in enumerate(current_dir_list):
        # This is needed for choosing the right connector or a blank connector
        is_last = index == current_dir_list_len - 1
        connector = CONNECTOR_L if is_last else CONNECTOR_T

        # Print current-level connector
        print(f"{prefix}{connector} ", end="")
        if path_obj.is_dir():
            print(f"📂 {colorama.Fore.BLUE}{path_obj.name}/")
            # Extend the prefix for the next level
            prefix_extension = CONNECTOR_BLANK if is_last else CONNECTOR_I
            print_tree(path_obj, prefix + prefix_extension + " ")
        else:
            print(f"📜 {colorama.Fore.GREEN}{path_obj.name}")


print(f"📦 {colorama.Fore.BLUE}{user_input_dirpath.name}/")
print_tree(user_input_dirpath)
