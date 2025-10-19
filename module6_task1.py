import os


def total_salary(path: str) -> tuple[int, float]:
    """
    Calculates the total sum and mean of salaries from a given file path.

    Args:
        path (str): The file path in csv format containing names and salaries.
            e.g.:
                Alex Korp,3000
                Nikita Borisenko,2000
                Sitarama Raju,1000

    Returns:
        tuple[int,int]: where indexes are:
            [0]: The total sum of all salaries.
            [1]: The mean (average) salary.
    """
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return (0, 0)

    with open(path, "r") as salary_file:
        # Value for calculating the mean
        lines_count = 0
        # Sum of all salaries
        salary_sum = 0

        for line in salary_file:
            try:
                # strip() is needed to get rid of \n from the end of the line
                _, salary_raw = line.strip().split(",")
            except ValueError:
                print(f"Skipping malformed line: {line.strip()}")
                continue
            salary_sum += int(salary_raw)
            lines_count += 1

        # In case of empty file or all lines are malformed
        if lines_count == 0:
            return (0, 0)

        return (salary_sum, round(salary_sum / lines_count))


total, average = total_salary("files/task1/salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")

# Tests
print("--- Running tests ---")

PATH_PREFIX = "files/task1/"

total, average = total_salary(PATH_PREFIX + "salary_file.txt")
assert (total, average) == (6000, 2000)

total, average = total_salary(PATH_PREFIX + "salary_file_partially_broken.txt")
assert (total, average) == (4000, 2000)

total, average = total_salary(PATH_PREFIX + "salary_file_fully_broken.txt")
assert (total, average) == (0, 0)

total, average = total_salary(PATH_PREFIX + "salary_file_missing.txt")
assert (total, average) == (0, 0)
