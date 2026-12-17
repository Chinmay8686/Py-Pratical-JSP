import re

# Common patterns and techniques
# Technique 1: Word boundaries
text = "cat category scatter bat"

print(re.findall(r"\bcat\b", text))

# This matches the complete word cat, not category or scatter.

#Technique 2: Greedy and non-greedy matching

text = "<p>Hello</p><p>World</p>"

print(re.findall(r'<.*>', text))

print(re.findall(r'<.*?>', text))

#Technique 3: Case-insensitive matching

text = "Python PYTHON python"

print(re.findall (r'python', text, re. IGNORECASE))