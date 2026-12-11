import re
lines = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

def q_regex(line):
    reg = ''
    q = 0
    for c in line:
        if c != '?':
            if q != 0:
                reg += '[a-z]{' + str(q) + '}'
                q = 0
            reg += c
        else:
            q += 1
    if q != 0:
        reg += '[a-z]' + '{' + str(q) + '}'
        q = 0

    return reg

t = 0
for line in lines.split('\n'):
    print(line)
    reg = q_regex(line)
    pattern = rf"{reg}"
    repeat = ''
    for c in set(line):
        if repeat == '' and c == '?':
            continue
        repeat += c
        mult = int(len(line) / len(repeat)) + 1
        comp = repeat * mult 
        match = re.search(pattern, comp)
        if match is not None:
            print(len(repeat))
            t += len(repeat) 
            break
print(t)
