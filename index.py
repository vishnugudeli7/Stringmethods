# ==========================================================
# 50 PYTHON STRING QUESTIONS (BASIC TO MEDIUM)
# ==========================================================

# ----------------------------------------------------------
# 1. Find the length of a string
# ----------------------------------------------------------
s = "Python"
print("1.", len(s))

# ----------------------------------------------------------
# 2. Print the first character of a string
# ----------------------------------------------------------
print("2.", s[0])

# ----------------------------------------------------------
# 3. Print the last character of a string
# ----------------------------------------------------------
print("3.", s[-1])

# ----------------------------------------------------------
# 4. Convert a string to uppercase
# ----------------------------------------------------------
print("4.", s.upper())

# ----------------------------------------------------------
# 5. Convert a string to lowercase
# ----------------------------------------------------------
print("5.", s.lower())

# ----------------------------------------------------------
# 6. Reverse a string
# ----------------------------------------------------------
print("6.", s[::-1])

# ----------------------------------------------------------
# 7. Check whether a string is a palindrome
# ----------------------------------------------------------
s = "madam"
print("7.", s == s[::-1])

# ----------------------------------------------------------
# 8. Count the number of vowels in a string
# ----------------------------------------------------------
s = "education"
vowels = "aeiou"
count = 0

for ch in s.lower():
    if ch in vowels:
        count += 1

print("8.", count)

# ----------------------------------------------------------
# 9. Count the number of consonants in a string
# ----------------------------------------------------------
count = 0

for ch in s.lower():
    if ch.isalpha() and ch not in vowels:
        count += 1

print("9.", count)

# ----------------------------------------------------------
# 10. Count occurrence of a given character
# ----------------------------------------------------------
s = "banana"
print("10.", s.count("a"))

# ----------------------------------------------------------
# 11. Remove all spaces from a string
# ----------------------------------------------------------
s = "Hello World Python"
print("11.", s.replace(" ", ""))

# ----------------------------------------------------------
# 12. Replace all occurrences of a character
# ----------------------------------------------------------
s = "banana"
print("12.", s.replace("a", "x"))

# ----------------------------------------------------------
# 13. Check whether string starts with substring
# ----------------------------------------------------------
s = "Python Programming"
print("13.", s.startswith("Python"))

# ----------------------------------------------------------
# 14. Check whether string ends with substring
# ----------------------------------------------------------
print("14.", s.endswith("ing"))

# ----------------------------------------------------------
# 15. Find index of first occurrence
# ----------------------------------------------------------
s = "banana"
print("15.", s.find("a"))

# ----------------------------------------------------------
# 16. Extract first 3 characters
# ----------------------------------------------------------
s = "Python"
print("16.", s[:3])

# ----------------------------------------------------------
# 17. Extract last 4 characters
# ----------------------------------------------------------
s = "Programming"
print("17.", s[-4:])

# ----------------------------------------------------------
# 18. Count words in a sentence
# ----------------------------------------------------------
s = "I love Python programming"
print("18.", len(s.split()))

# ----------------------------------------------------------
# 19. Convert sentence into list of words
# ----------------------------------------------------------
print("19.", s.split())

# ----------------------------------------------------------
# 20. Join list into string
# ----------------------------------------------------------
words = ["I", "love", "Python"]
print("20.", " ".join(words))

# ----------------------------------------------------------
# 21. Remove leading and trailing spaces
# ----------------------------------------------------------
s = "   Python   "
print("21.", s.strip())

# ----------------------------------------------------------
# 22. Count uppercase letters
# ----------------------------------------------------------
s = "PyTHon"
count = 0

for ch in s:
    if ch.isupper():
        count += 1

print("22.", count)

# ----------------------------------------------------------
# 23. Count lowercase letters
# ----------------------------------------------------------
count = 0

for ch in s:
    if ch.islower():
        count += 1

print("23.", count)

# ----------------------------------------------------------
# 24. Check whether string contains only digits
# ----------------------------------------------------------
s = "12345"
print("24.", s.isdigit())

# ----------------------------------------------------------
# 25. Check whether string contains only alphabets
# ----------------------------------------------------------
s = "Python"
print("25.", s.isalpha())

# ----------------------------------------------------------
# 26. Check whether string contains only alphanumeric characters
# ----------------------------------------------------------
s = "Python123"
print("26.", s.isalnum())

# ----------------------------------------------------------
# 27. Capitalize first letter of a string
# ----------------------------------------------------------
s = "python"
print("27.", s.capitalize())

# ----------------------------------------------------------
# 28. Capitalize first letter of every word
# ----------------------------------------------------------
s = "python programming language"
print("28.", s.title())

# ----------------------------------------------------------
# 29. Swap uppercase to lowercase and vice versa
# ----------------------------------------------------------
s = "PyTHon"
print("29.", s.swapcase())

# ----------------------------------------------------------
# 30. Frequency of each character
# ----------------------------------------------------------
s = "banana"

freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

print("30.", freq)

# ----------------------------------------------------------
# 31. Remove duplicate characters
# ----------------------------------------------------------
s = "programming"
result = ""

for ch in s:
    if ch not in result:
        result += ch

print("31.", result)

# ----------------------------------------------------------
# 32. Most frequent character
# ----------------------------------------------------------
s = "banana"

freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

print("32.", max(freq, key=freq.get))

# ----------------------------------------------------------
# 33. First non-repeating character
# ----------------------------------------------------------
s = "aabbcdde"

for ch in s:
    if s.count(ch) == 1:
        print("33.", ch)
        break

# ----------------------------------------------------------
# 34. Second most frequent character
# ----------------------------------------------------------
from collections import Counter

s = "banana"

freq = Counter(s)

sorted_chars = sorted(freq.items(),
                      key=lambda x: x[1],
                      reverse=True)

print("34.", sorted_chars[1][0])

# ----------------------------------------------------------
# 35. Check whether two strings are anagrams
# ----------------------------------------------------------
s1 = "listen"
s2 = "silent"

print("35.", sorted(s1) == sorted(s2))

# ----------------------------------------------------------
# 36. Find the longest word
# ----------------------------------------------------------
s = "I love Python programming"

words = s.split()

print("36.", max(words, key=len))

# ----------------------------------------------------------
# 37. Find the shortest word
# ----------------------------------------------------------
print("37.", min(words, key=len))

# ----------------------------------------------------------
# 38. Remove all vowels from a string
# ----------------------------------------------------------
s = "education"

result = ""

for ch in s:
    if ch.lower() not in "aeiou":
        result += ch

print("38.", result)

# ----------------------------------------------------------
# 39. Generate all possible substrings
# ----------------------------------------------------------
s = "abc"

print("39.")
for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        print(s[i:j])

# ----------------------------------------------------------
# 40. Longest substring without repeating characters
# ----------------------------------------------------------
s = "abcabcbb"

seen = set()
left = 0
max_len = 0

for right in range(len(s)):
    while s[right] in seen:
        seen.remove(s[left])
        left += 1

    seen.add(s[right])

    max_len = max(max_len, right - left + 1)

print("40.", max_len)

# ==========================================================
# BONUS QUESTIONS
# ==========================================================

# ----------------------------------------------------------
# 41. Compress a string (aaabbcc -> a3b2c2)
# ----------------------------------------------------------
s = "aaabbcc"

result = ""
count = 1

for i in range(1, len(s)):
    if s[i] == s[i - 1]:
        count += 1
    else:
        result += s[i - 1] + str(count)
        count = 1

result += s[-1] + str(count)

print("41.", result)

# ----------------------------------------------------------
# 42. Check whether one string is rotation of another
# ----------------------------------------------------------
s1 = "abcd"
s2 = "cdab"

print("42.", len(s1) == len(s2) and s2 in (s1 + s1))

# ----------------------------------------------------------
# 43. Separate digits and alphabets
# ----------------------------------------------------------
s = "abc123xyz456"

letters = ""
digits = ""

for ch in s:
    if ch.isalpha():
        letters += ch
    elif ch.isdigit():
        digits += ch

print("43. Letters =", letters)
print("43. Digits =", digits)

# ----------------------------------------------------------
# 44. Find duplicate characters
# ----------------------------------------------------------
s = "programming"

duplicates = set()

for ch in s:
    if s.count(ch) > 1:
        duplicates.add(ch)

print("44.", duplicates)

# ----------------------------------------------------------
# 45. Count special characters
# ----------------------------------------------------------
s = "abc@123#$"

count = 0

for ch in s:
    if not ch.isalnum():
        count += 1

print("45.", count)

# ----------------------------------------------------------
# 46. Character with maximum consecutive occurrence
# ----------------------------------------------------------
s = "aaabbbbcc"

max_char = s[0]
max_count = 1
current_count = 1

for i in range(1, len(s)):
    if s[i] == s[i - 1]:
        current_count += 1
    else:
        current_count = 1

    if current_count > max_count:
        max_count = current_count
        max_char = s[i]

print("46.", max_char, max_count)

# ----------------------------------------------------------
# 47. Reverse each word in a sentence
# ----------------------------------------------------------
s = "I love Python"

words = s.split()

result = []

for word in words:
    result.append(word[::-1])

print("47.", " ".join(result))

# ----------------------------------------------------------
# 48. Reverse order of words
# ----------------------------------------------------------
s = "I love Python"

print("48.", " ".join(s.split()[::-1]))

# ----------------------------------------------------------
# 49. Convert string into frequency dictionary
# ----------------------------------------------------------
s = "banana"

freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

print("49.", freq)

# ----------------------------------------------------------
# 50. Check whether string contains all vowels
# ----------------------------------------------------------
s = "Education is a beautiful audio experience"

required = set("aeiou")
found = set()

for ch in s.lower():
    if ch in required:
        found.add(ch)

print("50.", found == required)