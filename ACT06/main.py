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

word = "123-Sari-sari'store-";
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
text = ["sari-sari", "", "hello", "at", "a"]
min_len = 3;

STOP_WORDS = ["the", "a", "is", "and", "to", "of", "in", "it", "or", "for", "on", "with"]
filtered_list = []
cleaned_words_length = len(text)
for i in range(cleaned_words_length):
    if text[i] != "" and len(text[i]) >= min_len and text[i] not in STOP_WORDS:
        filtered_list.append(text[i])

print(filtered_list)