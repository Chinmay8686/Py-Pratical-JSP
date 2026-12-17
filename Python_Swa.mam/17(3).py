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