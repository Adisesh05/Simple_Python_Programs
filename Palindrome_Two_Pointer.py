def is_palindrome(value):
    # Convert number to string if needed
    s = str(value)
    
    # Two-pointer approach
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

# --- Main program ---
data = input("Enter a string or number: ")

# If it's a number-like string, convert to int for numeric type
if data.isdigit():
    data = int(data)

if is_palindrome(data):
    print(f"{data} is a palindrome")
else:
    print(f"{data} is NOT a palindrome")