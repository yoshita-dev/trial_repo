def is_palindrome(s):
    cleaned = ''.join(s.lower().split())
    return cleaned == cleaned[::-1]

# Test
words = ["radar", "hello", "racecar", "world"]
for word in words:
    print(f"{word}: {is_palindrome(word)}")