from pathlib import Path
import json

username = input("Enter your username : ")
Path = Path('username.json')
content = json.dumps(username)
Path.write_text(content)
print(f"We will remember when you come back {username}")
# now my username saves 

# i login again and verify is it true or not
from pathlib import Path
import json
Path = Path('username.json')
if Path.exists():
    content=Path.read_text()
    username = json.loads(content)
    print(f"Wellcome back {username}")
else:
    username = input("Enter your name :")
    content = json.dumps(username)
    Path.write_text(content)
    print(f"We will remember when you come back {username}")