t = 1080

start   = t % 10                  # % means remainder after division
step    = 1
k       = 3 + t % 3               # how many top words you report
min_len = 2 + (t // 100) % 3      # shortest word length that is kept
STEPS = [1, 3, 7, 9]

print("t:", t)
print("start", start)
print("step:", step)
print("k:", k)
print("min_len", min_len)


sentence_numbers1 =(start + 0 * step) % 10
sentence_numbers2 =(start + 1 * step) % 10
sentence_numbers3 =(start + 2 * step) % 10
sentence_numbers4 =(start + 3 * step) % 10
sentence_numbers5 =(start + 4 * step) % 10

print(sentence_numbers1)
print(sentence_numbers2)
print(sentence_numbers3)
print(sentence_numbers4)
print(sentence_numbers5)

print("====================================")
start   = t % 10                  # % means remainder after division
step    = STEPS[(t // 10) % 4]
sentence_numbers = []

for i in range(5):
    sentence_numbers.append((start + i * step) % 10)
    print(sentence_numbers[i])


print("t:", t)
print("start", start)
print("step:", step)
print("k:", k)
print("min_len", min_len)


print("==================== MY SIGNATURE IS ===============================")
last4 = str(1080)

DIGIT_WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]

signature = "My signature is"
for i in range(4):
    temp = last4[i]
    temp = int(temp)
    signature += " "
    signature += DIGIT_WORDS[temp]
signature += "."

print(signature)



print("================== CLEANED WORD ==================================")

word = "123-Sari-sari'store-"
word_length = len(word)
word = word.lower()
cleaned_word =""

for i in range(word_length):
    letter = word[i]
    if letter.isalpha():
        cleaned_word += letter
    elif letter == "-":
        if i != 0 and i != word_length - 1:
            if word[i+1].isalpha() and word[i-1].isalpha():
                cleaned_word += letter

print(cleaned_word)


print("==================FILTERED LIST==================")
sentences = ["hello", "this", "is", "a", "trial", "acorn", "acorn", "trial", "hello", "hello", "kaito", "akio", "nori", "koaru", "jhin", "kazu"]
min_len = 3

STOP_WORDS = ["the", "a", "is", "and", "to", "of", "in", "it", "or", "for", "on", "with"]
filtered_list = []
cleaned_words_length = len(sentences)
for i in range(cleaned_words_length):
    if sentences[i] != "" and len(sentences[i]) >= min_len and sentences[i] not in STOP_WORDS:
        filtered_list.append(sentences[i])

print(filtered_list)


print("====================COUNT====================================")
counted_words = []
counts = []
index = 0
for word in filtered_list:
    if word in counted_words:
        index = counted_words.index(word)
        counts[index] += 1
    else:
        counted_words.append(word)
        counts.append(1)
print("UNSORTED")
print(counted_words, counts)   

for i in range(len(counted_words)):
    for j in range(len(counted_words) - 1):
        if counted_words[j] > counted_words[j+1]:
            temp_word = counted_words[j]
            temp_count = counts[j]
            counted_words[j] = counted_words[j+1]
            counts[j] = counts[j+1]
            counted_words[j+1] = temp_word
            counts[j+1] = temp_count

alphabetically_sorted = []

for i in range(len(counted_words)):
    alphabetically_sorted.append([counted_words[i], counts[i]])


print("SORTED")
print(alphabetically_sorted)


print("===============top k========================")
pairs = []
for i in range(len(counted_words)):
    pairs.append((counted_words[i], counts[i]))
k = 2; # number of pairs to be returned

for i in range(len(pairs)):
    for j in range(len(pairs) - 1):
        if pairs[j][1] < pairs[j+1][1]:
            temp = pairs[j]
            pairs[j] = pairs[j+1]
            pairs[j+1] = temp

pairs_to_be_returned = []

for i in range(k):
    pairs_to_be_returned.append(pairs[i])

print("K:", + k)
print(pairs_to_be_returned)


print("=====================longestword============")



for i in range(len(alphabetically_sorted)):
    for j in range(len(alphabetically_sorted) - 1):
        if len(alphabetically_sorted[j][0]) < len(alphabetically_sorted[j+1][0]):
            temp = alphabetically_sorted[j]
            alphabetically_sorted[j] = alphabetically_sorted[j+1]
            alphabetically_sorted[j+1] = temp
longest = alphabetically_sorted[0][0]

print(longest)