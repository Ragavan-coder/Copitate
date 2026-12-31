import re
text = "Python_123!"
r = re.findall(r"\w", text)
print("".join(r))
