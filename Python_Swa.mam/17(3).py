#1. Basic character matching

import re

text = "Python is powerful"

print(re.findall("Python", text))

print(re.findall("power", text))

['Python']

['power']

#3. Understanding repetition operators

text = "a aa aaa aaaa bab abb"

print(re.findall(r'a*', text))

print(re.findall (r'a+', text))


print(re.findall (r'a?', text))#3. Understanding repetition operators

text = "a aa aaa aaaa bab abb"

print(re.findall(r'a*', text))

print(re.findall (r'a+', text))


print(re.findall (r'a?', text))

# 4. Character classes

text = "Python123 Jaya456 C++"

print(re.findall(r' [A-Z]', text))

print(re.findall(r' [0-9]', text))

print(re.findall (r' [A-Za-z]+', text))

# 5. Grouping and alternation

text = "I like Python and Java"

pattern = r"Python | Java"

print(re.findall (pattern, text))

#Grouping example:
text = "2025-12-16"
pattern = r"(\d{4})-(\d{2})-(\d{2})"
result = re.search(pattern, text)

if result:
    print(result.group(0))
    print(result.group(1))
    print(result.group(2))
    print(result.group(3))