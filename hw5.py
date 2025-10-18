from collections import Counter

# Ask user for input
text = input("Enter a sentence or paragraph: ")

# Clean and split text
words = text.lower().split()

# Count total words
total_words = len(words)

# Count occurrences using Counter
word_count = Counter(words)

# Most common word
most_common_word, freq = word_count.most_common(1)[0]

# Output results
print(f"\nTotal words: {total_words}")
print("\nWord frequencies:")
for word, count in word_count.items():
    print(f"{word}: {count}")

print(f"\nMost frequent word: '{most_common_word}' (appeared {freq} times)")