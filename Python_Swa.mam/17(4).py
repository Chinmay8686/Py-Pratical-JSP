import re

# Common patterns and techniques
# Technique 1: Word boundaries
text = "cat category scatter bat"

print(re.findall(r"\bcat\b", text))

# This matches the complete word cat, not category or scatter.