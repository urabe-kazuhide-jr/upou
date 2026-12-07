# CMSC 202 ACT-06: Unique-Corpus Text Pipeline
# ACT06_text_pipeline.py - starter file
#
# Student number: ____________   Name: ______________________
#
# This is your FRIENDLY program. Use friendly prompts and messages here.
# You may copy your eight functions from act06_solution.py (or write them
# here first and copy them there). Document every function: what it
# receives and what it returns. Follow the allowed constructs in the
# handout: no dictionaries, sets, import, .count(), max(), min(), sum(),
# lambda, comprehensions, open(), global, or try/except.

# ---------------------------------------------------------------------
# GIVEN DATA (copy exactly; do not change)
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
# THE EIGHT REQUIRED FUNCTIONS
# ---------------------------------------------------------------------

# FINISHED - RETURNS A LIST OF THE 5 SENTENCE NUMBERS OF YOUR CORPUS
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


# FINISHED - MY SIGNATURE IS ONE TWO THREE FOUR.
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

# FINISHED - RETURNS A WORD IN LOWERCASE, KEEPING ONLY LETTERS AND HYPHENS IN BETWEEN LETTERS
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

# FINISHED RETURNS THE LIST OF CLEANED WORDS, ALL EXCEPTIONS REMOVED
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

# FINISHED PARALLEL LISTS, WORD, COUNT - IF WORD IS IN LIST, GET THE INDEX, FIND COUNT USING THE INDEX, ADD 1, ELSE, JUST APPEND WORD AND COUNT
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

# FINISHED, SORTED WITH HIGHEST COUNT, ALPHABETICAL. RETURNS K NUMBER OF PAIRS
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

# FINISHED: LONGEST WORD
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
# YOUR HELPER FUNCTIONS (for example: check the student number format,
# find the positions of a word in the kept words)
# ---------------------------------------------------------------------
# TODO

# helper function - put the get student number outside main, to make the main cleaner
def get_student_number():
    valid = False

    while not valid:
        student_number = input("Enter your student number (YYYY-NNNNN):")
        if(len(student_number) == 10):  
            if student_number[:4].isdigit() and student_number[4] == "-" and student_number [5:].isdigit():
                valid = True
        else:
            print("That does not look like a student number. Example: 2026-12345")
    print()
    return student_number


def computation_and_sentence_numbers(student_number):
    t = int(student_number[-4:])
    STEPS = [1, 3, 7, 9]
    sentence_numbers = []
    start   = t % 10
    step    = STEPS[(t // 10) % 4]        # 
    k       = 3 + t % 3                   # how many top words (3 to 5)
    min_len = 2 + (t // 100) % 3          # shortest kept word (2 to 4)

    for i in range(5):
        sentence_numbers.append((start + i * step) % 10)
    print("t = ", t, "| k = ", k, "| min_len = ", min_len, "| sentences = ", sentence_numbers)
    print("")
    return t, k, min_len, sentence_numbers


def get_corpus(sentence_numbers, signature):
    corpus = []
    print("Your corpus: ")
    for i in range(len(sentence_numbers)):
        corpus.append(SENTENCES[sentence_numbers[i]])
        print("    ",corpus[i])
    corpus.append(signature)
    print("    ",corpus[-1])
    corpus = " ".join(corpus)
    return corpus
# ---------------------------------------------------------------------
# MAIN PROGRAM
# ---------------------------------------------------------------------
# FINISHED - get student number - ask for input until it's valid
student_number = get_student_number()      

# FINISHED: compute t, k, min_len and the sentence numbers; print them
t, k, min_len, sentence_numbers = computation_and_sentence_numbers(student_number)

# FINISHED: build the corpus (5 sentences in order + signature line, one
#         space between them) and print it
signature = signature_line(student_number[-4:])
corpus = get_corpus(sentence_numbers, signature)

# FINISHED: run the pipeline (tokenize, count_words, top_k)
filtered_list = tokenize(corpus, min_len)
# FINISHED: print the Word Frequency Report (word: count, alphabetical)
counted_words = count_words(filtered_list)
# FINISHED: print the ranked top k, the four statistics, the longest word,
#         and the fingerprint code
top_k_words = top_k(counted_words, k)

# stats
characters = len(corpus)
raw_words = len(corpus.split())
kept = len(filtered_list)
distinct = len(counted_words)

print("Word Frequency Report")

for word, count in counted_words:
    print(word, ":", count)

print("")

print("Top", k, "words:")
c = 0   
for word, count in top_k_words:
    c += 1
    print(c, ". ", word, "(", count, ")")
print("")

print("Characters:", characters, "Raw words:", raw_words, "Kept words:", kept, "Distinct words:", distinct)
# longest word
longest = longest_word(counted_words)
print("Longest word:", longest)

# fingerprint
fingerprint = make_fingerprint(top_k_words, kept, distinct)
print("Fingerprint:", fingerprint)
print("")   

# FINISHED: look-up loop: ask for a word, clean it, print its count and
#         positions (the first kept word is position 1); stop on Enter


valid = False
while not valid:
    found = False
    word = input("Look up a word (press Enter to stop): ")
    if word == "":
        print("Done. Salamat!")
        valid = True
    else:
        cleaned_word = clean_word(word)
        count = 0
        positions = []

        for i in range(len(filtered_list)):
            if cleaned_word == filtered_list[i]:
                count += 1
                positions.append(i + 1)
                
        if count > 0:
            print("'", cleaned_word, "' appears", count, "time(s), at position(s):", positions)
        else:
            print("'", cleaned_word, "' is not among the kept words.")
