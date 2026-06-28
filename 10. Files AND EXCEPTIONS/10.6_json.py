from pathlib import Path
import json
num = [2,3,5,7,11,13]
path = Path('num.json')
content = json.dumps(num)
path.write_text(content)
# Here this code dumps the string into tthe seprate file

# Restoring that data 
from pathlib import Path
import json
path = Path('num.json')
content = path.read_text()
num = json.loads(content)
print(num)