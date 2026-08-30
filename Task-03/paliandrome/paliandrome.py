x = 121
if x < 0:
    is_palindrome = False
else:
    s = str(x)
    is_palindrome = s == s[::-1]

print(is_palindrome)
