from collections import Counter
import re

# Get input from user
print("Enter a paragraph of text:")
text = input().strip()

# Clean text and split into words (lowercase, letters only)
words = re.findall(r'[a-zA-Z]+', text.lower())

# Count word frequencies
word_count = Counter(words)

# Get top 5 most frequent words
top_5 = word_count.most_common(5)

# Display results
print(f"\nTop {len(top_5)} most frequent words:")
print("-" * 30)
for i, (word, count) in enumerate(top_5, 1):
    print(f"{i}. {word}: {count}")
    