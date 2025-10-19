def generate_reg_numbers(year, branch, start, end):
    reg_numbers = []
    for i in range(start, end + 1):
        reg_no = f"{year}{branch}{i:03d}"
        reg_numbers.append(reg_no)
    return reg_numbers


# Example usage:
year = input("Enter admission year (e.g. 2025): ")
branch = input("Enter branch code (e.g. CSE): ")
start = int(input("Enter starting roll number: "))
end = int(input("Enter ending roll number: "))

numbers = generate_reg_numbers(year, branch, start, end)

print("\nGenerated Registration Numbers:")
for n in numbers:
    print(n)
