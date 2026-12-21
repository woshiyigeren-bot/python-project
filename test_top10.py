import re
from collections import Counter

def count(text: str):
    words = re.findall(r'[a-zA-Z]+', text.lower())
    cnt = Counter(words)
    return cnt.most_common(10)

def test_count_word_frequency():
    sample = "hello hello world python python python"
    res = count(sample)
    assert ("python", 3) in res
    assert ("hello", 2) in res
    assert ("world", 1) in res

if __name__ == "__main__":
    with open("1.txt", "r") as f:
        text = f.read()
    print(count(text))
