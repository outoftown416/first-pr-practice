def capitalize(s):
    if not s:
        return s
    return s[0].upper() + s[1:]


def reverse(s):
    return s[::-1]


def is_palindrome(s):
    cleaned = s.lower()
    return cleaned == cleaned[::-1]
