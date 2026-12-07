# CMSC 202 ACT-06 Problem Set: Unique-Corpus Text Pipeline
# Student number: ____________   Name: ______________________
#
# Complete every part marked TODO. Keep the function names and parameters
# exactly as given. Do NOT change the GIVEN DATA, the input line, or the
# 11 print lines at the end: they are checked automatically.
#
# Allowed: def/return, variables, arithmetic, if/elif/else, for and while,
# strings (indexing, slicing, +, in, and the methods lower, upper, split,
# strip, isalpha, isdigit, join), lists and tuples (indexing, slicing,
# append, index, insert, in, sort), and the built-ins input, print,
# int, str, len, range, sorted, list, tuple.
# NOT allowed: dictionaries, sets, import, lambda, comprehensions,
# one-line "x if c else y", the .count() method, max(), min(), sum(),
# open(), global, try/except.

# ---------------------------------------------------------------------
# GIVEN DATA (do not change)
# ---------------------------------------------------------------------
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

STOP_WORDS = ["the", "a", "is", "and", "to", "of", "in", "it", "or", "for", "on", "with"]

STEPS = [1, 3, 7, 9]

DIGIT_WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


# ---------------------------------------------------------------------
# F - The eight functions (each must RETURN its answer, not print it)
# ---------------------------------------------------------------------
def pick_indices(t):
    """Return a list of the 5 sentence numbers of your corpus, in order:
    start = t % 10, step = STEPS[(t // 10) % 4], and sentence number i
    (i = 0, 1, 2, 3, 4) is (start + i * step) % 10."""
    
    start   = t % 10                  # % means remainder after division
    step    = STEPS[(t // 10) % 4]
    sentence_numbers = []

    for i in range(5):
        sentence_numbers.append((start + i * step) % 10)

    return sentence_numbers


def signature_line(last4):
    """last4 is the text of the last 4 digits of the student number.
    Return "My signature is " + the four digit words, separated by one
    space, + ".". Use DIGIT_WORDS.
    Example: signature_line("0042") returns
    "My signature is zero zero four two." """

    signature = "My signature is"
    last4 = str(last4)
    for i in range(4):
        temp = last4[i]
        temp = int(temp)
        signature += " "
        signature += DIGIT_WORDS[temp]
    signature += "."

    return signature


def clean_word(word):
    """Return word in lowercase, keeping only letters and hyphens,
    with any hyphens at the very start or end removed.
    Example: clean_word('"Sari-sari,') returns 'sari-sari'."""
    word = word.lower()
    cleaned_word = ""

    for i in range(len(word)):
        letter = word[i]
        
        if letter.isalpha():
            cleaned_word += letter
        elif letter == "-":
            if i != 0 and i != len(word) - 1:
                if word[i+1].isalpha() and word[i-1].isalpha():
                    cleaned_word += letter

    return cleaned_word


def tokenize(text, min_len):
    """Return the list of cleaned words of text, in their original order.
    Leave out a cleaned word if it is empty, if it is in STOP_WORDS,
    or if it has fewer than min_len characters."""
    # text is the list of all the sentences:
    # what I need to do is convert all the letters to lowercase then assign it to a new list
    filtered_list = []

    # Split the sentences into words and clean them
    temp_words = text.split()
    for i in range(len(temp_words)):
        cleaned_word = clean_word(temp_words[i])
        if cleaned_word != "":
            if cleaned_word not in STOP_WORDS:
                if len(cleaned_word) >= min_len:
                    filtered_list.append(cleaned_word)
    return filtered_list


def count_words(words):
    """Return a list of (word, count) tuples, one for each different word,
    in alphabetical order. No dictionaries."""
    counted_words = []
    counts = []
    
    for word in words:
        if word in counted_words:
            index = counted_words.index(word)
            counts[index] += 1
        else:
            counted_words.append(word)
            counts.append(1)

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
        alphabetically_sorted.append((counted_words[i], counts[i]))

    return alphabetically_sorted


def top_k(pairs, k):
    """pairs is an alphabetical list of (word, count) tuples.
    Return the k tuples with the highest counts, highest first.
    Tuples with the same count stay in alphabetical order.
    If there are fewer than k tuples, return all of them (ranked)."""
    temp_pairs = pairs[:]
    for i in range(len(temp_pairs)):
        for j in range(len(temp_pairs) - 1):
            if temp_pairs[j][1] < temp_pairs[j+1][1]:
                temp = temp_pairs[j]
                temp_pairs[j] = temp_pairs[j+1]
                temp_pairs[j+1] = temp
    pairs_to_be_returned = []

    if k > len(temp_pairs):
        k = len(temp_pairs)

    for i in range(k):
        pairs_to_be_returned.append(temp_pairs[i])

    return pairs_to_be_returned


def longest_word(pairs):
    """Return the longest word in pairs. If several words are equally long,
    return the one that comes first alphabetically. Return "" if pairs is empty."""
    longest = ""

    for i in range(len(pairs)):
        word = pairs[i][0]

        if len(word) > len(longest):
            longest = word

        elif len(word) == len(longest):
            if word < longest:
                longest = word
    return longest

def make_fingerprint(top, kept, distinct):
    """Return the first letters of the words in top, in order and in
    UPPERCASE, then "-", then kept, then "-", then distinct.
    Example: make_fingerprint([("rain", 2), ("barangay", 2)], 50, 44)
    returns "RB-50-44"."""
    fingerprint = ""

    for i in range(len(top)):
        fingerprint += top[i][0][0].upper()
    fingerprint += "-"
    fingerprint += str(kept)
    fingerprint += "-"
    fingerprint += str(distinct)
    return fingerprint


# ---------------------------------------------------------------------
# INPUT (given - do not change)
# input() has NO prompt text on purpose: the autograder reads the output.
# ---------------------------------------------------------------------
student_number = input()        # text, for example 2026-12345
t = int(student_number[-4:])

# ---------------------------------------------------------------------
# P1 - Your personal values
# ---------------------------------------------------------------------
k = 3 + t % 3            # DONE: replace 0 with the formula for k
min_len =  2 + (t // 100) % 3      # DONE: replace 0 with the formula for min_len

# ---------------------------------------------------------------------
# P2 - Build your corpus: your 5 sentences in order, then your signature
#      line, all joined by ONE space
# ---------------------------------------------------------------------
indices = pick_indices(t)
corpus = []
signature = signature_line(student_number[-4:])
for i in range(len(indices)):
    corpus.append(SENTENCES[indices[i]])
corpus.append(signature)
corpus = " ".join(corpus)
# ---------------------------------------------------------------------
# P3 - Run the pipeline
# ---------------------------------------------------------------------
words = tokenize(corpus, min_len)
pairs = count_words(words)
top = top_k(pairs, k) 

# ---------------------------------------------------------------------
# OUTPUT (given - do not change these 11 lines)
# ---------------------------------------------------------------------
print("t:", t)
print("k:", k)
print("min_len:", min_len)
print("sentences:", indices)
print("chars:", len(corpus))
print("raw_words:", len(corpus.split()))
print("kept_words:", len(words))
print("distinct_words:", len(pairs))
print("top_k:", top)
print("longest:", longest_word(pairs))
print("FINGERPRINT:", make_fingerprint(top, len(words), len(pairs)))
