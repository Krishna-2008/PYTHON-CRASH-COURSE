from pathlib import Path
Path = Path("hi.txt")
try:
    contents = Path.read_text(encoding='utf-8')
except FileNotFoundError :
    print(f"Sorry,the file {Path} does not exist")