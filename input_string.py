import csv
import io
import os

def read_quoted_line_as_list(input_line):

    f = io.StringIO(input_line)
    reader = csv.reader(f)

    try:
        row_list = next(reader)
        return row_list
    except StopIteration:
        return []

# --- Example Usage ---

os.system('cls' if os.name == 'nt' else 'clear')
# Example 1: Standard quoted input
line1 = 'item1, "this is a single item", item3, item4'
result1 = read_quoted_line_as_list(line1)
print(f"Input:  {line1}")
print(f"Output: {result1}")
print(f"Length of output list: {len(result1)}\n")

# Example 2: Input directly from a user via input()
# When prompted, type something like:
# 'Data A', 'Data B with comma, inside quotes', "Data C"

# user_input = input("Enter your quoted data line: ")
# result2 = read_quoted_line_as_list(user_input)
# print(f"\nUser Output: {result2}")
