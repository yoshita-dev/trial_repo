from collections import Counter

def count_words(text):
    words = text.lower().split()
    return Counter(words)

# Example
sample = "the quick brown fox jumps over the lazy dog the fox"
counts = count_words(sample)
print("Word frequencies:")
for word, count in counts.most_common():
    print(f"  {word}: {count}")