import re
from collections import Counter
def count():
    with open('1.txt','r') as f:
        text = f.read()
    words = re.findall(r'[a-zA-Z]+',text.lower())
    cnt = Counter(words)
    return cnt.most_common(10)
print(count())
