# 03-07-01
# Problem: https://github.com/MrDebono/python-practice/blob/main/Unit-03/Chapter-07/03-07-01.md

message = input()
key = int(input())
result = ""

for char in message:
    if char == " ":
        result += " "
    else:
        position = ord(char) - ord("A")
        new_position = (position + key) % 26
        result += chr(new_position + ord("A"))

print(result)
