from pathlib import Path
path = Path('10. Files AND EXCEPTIONS/pi.txt')
content = path.read_text()
print(content)
# It read it like a string

from pathlib import Path
path = Path('10. Files AND EXCEPTIONS/pi.txt')
content = path.read_text()
lines = content.splitlines()
for line in lines:
    print(line)
 # It read it like a list so it is more efficient way


from pathlib import Path
path = Path('10. Files AND EXCEPTIONS/pi.txt')
content = path.read_text()
lines = content.splitlines()

pi_string = ""
for line in lines:
    pi_string += line
print(pi_string)
print(len(pi_string))

# now we start writing in file
from pathlib import Path
path = Path('10. Files AND EXCEPTIONS/pi.txt')
path.write_text("this is the value of pi")
# jis file me mene abhi text luikha usme phele pi ki value thi per mane jese hi text likha vo overwrite ho gai

# Writing multiple lines
from pathlib import Path

content = "r here i am writing many lines\n"
content+= "this is second line\n"
content+= " and this is third line"

path = Path('10. Files AND EXCEPTIONS/pi.txt')
path.write_text(content)