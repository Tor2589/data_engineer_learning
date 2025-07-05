#Regex
'''
| Function       | What it Does                              |
| -------------- | ----------------------------------------- |
| `re.search()`  | Searches for the **first match**          |
| `re.findall()` | Returns a **list of all matches**         |
| `re.match()`   | Checks if the **start of string matches** |
| `re.sub()`     | Substitutes/matches and **replaces**      |
| `re.split()`   | Splits a string by matched pattern        |

Pattern	          Matches`	                  Example Match
.	          Any single character	          a, b, 1
\d	          Any digit                       0–9)	1, 5, 9
\w	          Any alphanumeric character	  a, 9, _
\s	          Any whitespace	          space, tab, \n
+	          One or more	                  \d+ → 123
*	          Zero or more	                  a* → aaa or ''
[]	          Set of characters	          [aeiou]
^	          Start of string	          ^Hello
$	          End of string	                  end$
()	          Grouping	(                  ab)+'
'''

import re

txt = ("This is 2nd test of 1st string")
match = re.search("test",txt)
if match:
    print("PRESENT",match.group())
else:
    print("NOT PRESENT")

numbers = re.findall(r'\d+', txt)   #We have added  r to make it as a raw string to tell python that /d is not an escape sequence
print(numbers)


text = "Sagar is  learning regex"
x = re.search("learning", text)

print("Matched:", x.group())     # Output: learning
print("Start at:", x.start())    # Output: 10
print("End at:", x.end())        # Output: 18
print("Span:", x.span())         # Output: (10, 18)

store = re.match("Sagar",text)             # match will return the matched result
if re.match:
    print(store.group())            
else:
    print("No Match")

replacer = re.sub("Sagar","Torpedo",text)    # Sub means replacer
print(replacer)

splitter = re.split("\s",text)     # split on space (a single whitespace character)
print(splitter)

splitter = re.split("\s+",text)     # split on space (one or more whitespace characters)
print(splitter)

splitter = re.split("\s*",text)     # split on each character ( zero or more whitespace characters)
print(splitter)





























































