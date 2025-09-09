# Python : Remove all whitespace from a string

import re

text = "Hi Welcome   to   Kphb"
print("Original text : ",text)
print("without whitespaces : ",re.sub(r'\s+','',text))