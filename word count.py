from collections import Counter

def count_word_frequency(text):
    words = text.split()  
    return Counter(words)

def get_top_n_words(word_freq, n=3):
    return word_freq.most_common(n)

def count_vowels(text):
    vowels = 'aeiouAEIOU'  
    return sum(1 for char in text if char in vowels)



paragraph = input("Enter text: ")


word_freq = count_word_frequency(paragraph)


top_words = get_top_n_words(word_freq)


vowel_count = count_vowels(paragraph)


print("\nWord Frequencies:")
for word, count in word_freq.items():
    print(f"{word}: {count}")

print("\nTop 3 Most Frequent Words:")
for word, count in top_words:
    print(f"{word}: {count}")

print("\nNumber of vowels in text:", vowel_count)
