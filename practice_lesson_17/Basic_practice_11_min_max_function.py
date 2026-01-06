def find_min(all_grades):
    """
    This function takes a list of grades and returns the minimum and maximum grades.
    """
    if not all_grades:
        return None  # Return None if the list is empty

    min_grade = min(all_grades)
    return min_grade


def find_max(all_grades):
    """
    This function takes a list of grades and returns the maximum and maximum grades.
    """
    if not all_grades:
        return None  # Return None if the list is empty

    max_grade = max(all_grades)
    return max_grade


grades = [99, 98, 15, 18, 65, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

print(f"the min and the max grades are: {find_min(grades)}")
print(f"the max and the max grades are: {find_max(grades)}")
