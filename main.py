import sys
from pathlib import Path

def write_entry(destination, text):
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode('utf-8'))

if __name__ == '__main__':
    text = 'Hindsightful'
    destination = sys.argv[1] if len(sys.argv) > 1 else '/output/entry.txt'
    write_entry(destination, text)