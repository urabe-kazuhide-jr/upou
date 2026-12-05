SENTENCES = [
    "Every morning, the jeepney driver waits at the corner while students buy pandesal and hot coffee.",
    "Online learning at UPOU lets students study at night, after work, and even during the rainy season.",
    "The rain fell on the rice fields; farmers checked the water, the seedlings, and the sky again.",
    "Lola's sari-sari store sells rice, coffee, candles, and load for students who study online.",
    "When the power goes out, students study by candlelight and wait for the signal to return.",
    "A well-loved barangay tanod walks the street at night and greets every jeepney driver by name.",
    "Typhoon signals change quickly, so the barangay posts updates online and checks on every family.",
    "Farmers sell their rice at the market, then buy coffee and pandesal before the long ride home.",
    "Students who learn to code write small programs, test them, fix them, and test them again!",
    "At the end of the day, the market closes, the rain stops, and the jeepney ride home begins.",
]


print("==========================enter student number=================")

valid = False

while(not valid):
    student_number = input("Enter your student number (YYYY-NNNNN):")
    if(len(student_number) == 10):  
        if student_number[:4].isdigit() and student_number[4] == "-" and student_number [5:]:
           valid = True
    else:
        print("That does not look like a student number. Example: 2026-12345")

print("student number:", student_number)


print("========================compute===================")
# TODO 2: compute t, k, min_len and the sentence numbers; print them

t = int(student_number[-4:])
STEPS = [1, 3, 7, 9]
sentence_numbers = []
start   = t % 10
step    = STEPS[(t // 10) % 4]        # 
k       = 3 + t % 3                   # how many top words (3 to 5)
min_len = 2 + (t // 100) % 3          # shortest kept word (2 to 4)

for i in range(5):
    sentence_numbers.append((start + i * step) % 10)

print("t:", t)
print("k:", k)
print("min_len", min_len)
print("sentence numbers:", sentence_numbers)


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

print("=====================make fingerprint============")

"""Return the first letters of the words in top, in order and in
UPPERCASE, then "-", then kept, then "-", then distinct.
Example: make_fingerprint([("rain", 2), ("barangay", 2)], 50, 44)
returns "RB-50-44"."""
# TODO
fingerprint = ""
top = [("rain", 2), ("barangay", 2)]
kept = 50
distinct = 44



for i in range(len(top)):
    fingerprint += top[i][0][0].upper()
fingerprint += "-"
fingerprint += str(kept)
fingerprint += "-"
fingerprint += str(distinct)

print(fingerprint)


print("==================== MY SIGNATURE IS ===============================")
last4 = str(t)

DIGIT_WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]

signature = "My signature is"
for i in range(4):
    temp = last4[i]
    temp = int(temp)
    signature += " "
    signature += DIGIT_WORDS[temp]
signature += "."

print(signature)

print("==================YOUR CORPUS================")
# TODO 3: build the corpus (5 sentences in order + signature line, one
#         space between them) and print it

corpus = []

for i in range(len(sentence_numbers)):
    corpus.append(SENTENCES[sentence_numbers[i]])
    print(corpus[i])
corpus.append(signature)
print(corpus[-1])