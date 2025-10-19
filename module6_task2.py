import os
from typing import TypedDict


class Cat(TypedDict):
    id: str
    name: str
    age: str


def get_cats_info(path: str) -> list[Cat]:
    """
    Reads cat information from a file and returns a list of cats.

    Args:
        path (str): The path to the file containing cat information.

    Returns:
        list[Cat]: A list of dictionaries, each representing a cat with 'id', 'name', and 'age' keys.
    """
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return []

    cats: list[Cat] = []

    with open(path, "r") as cats_file:
        for line in cats_file:
            try:
                # strip() is needed to get rid of \n from the end of the line
                cat_id, name, age = line.strip().split(",")
            except ValueError:
                print(f"Skipping malformed line: {line.strip()}")
                continue

            cats.append({"id": cat_id, "name": name, "age": age})

        return cats


cats_info = get_cats_info("files/task2/cats_file.txt")
print(cats_info)
