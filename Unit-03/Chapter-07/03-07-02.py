# 03-07-02
# Problem: https://github.com/MrDebono/python-practice/blob/main/Unit-03/Chapter-07/03-07-02.md

message = input()
k1 = int(input())
k2 = int(input())
k3 = int(input())

keys = [k1, k2, k3]
letter_count = 0
result = ""

for char in message:
    if char.isupper():
        start = ord("A")
    elif char.islower():
        start = ord("a")
    else:
        result += char
        continue

    key = keys[letter_count % 3]
    position = ord(char) - start
    new_position = (position + key) % 26
    result += chr(new_position + start)
    letter_count += 1

print(result)
