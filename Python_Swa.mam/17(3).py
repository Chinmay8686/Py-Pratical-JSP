#1. Basic character matching

import re

text = "Python is powerful"

print(re.findall("Python", text))

print(re.findall("power", text))

['Python']

['power']