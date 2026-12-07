# CMSC 202 ACT-07: File-Based Info Mini-System + Problem Set
# act07_solution.py - Problem Set skeleton
#
# Student number: ____________   Name: ______________________
#
# Complete every part marked TODO. Do not rename the functions or change
# their parameters. Do not change the GIVEN parts or the 11 print lines.
# Allowed: dictionaries, open() for reading and writing files, and
# everything from earlier weeks. Not allowed: import (so no csv module),
# .count(), max(), min(), sum(), lambda, comprehensions, one-line
# conditionals (x if c else y), sets, global, try/except.

# ---------------------------------------------------------------------
# GIVEN DATA AND GIVEN FUNCTION (copy exactly; do not change)
# ---------------------------------------------------------------------
ROW_BANK = [
    "H01,Santos,pechay,12",
    " h02 , reyes , Kangkong , 8",
    "H03,DELA CRUZ,talong,",
    "H04,Bautista,OKRA,5kg",
    "H05,garcia,sitaw,7",
    "H06,Mendoza,ampalaya,3,extra",
    "H07, Villanueva ,kamatis, 15 ",
    "h01,Santos,Pechay,12",
    "H08,Ramos,upo,-2",
    "H09,aquino,KALABASA,4",
    "H10,Castillo,mustasa,2.5",
    "H11,dela  cruz,kangkong,9",
    "H12,,okra,6",
    "H13 Santos,talong,10",
    "H14,REYES,pechay,06",
    "H05,Garcia,sitaw,7",
    "H15,Bautista,ampalaya,lima",
    "H16,Mendoza,Kamatis,11",
    "H17,villanueva,upo,0",
    "  H18 ,  Ramos,  sitaw ,5  ",
]

STEPS = [1, 3, 7, 9, 11, 13, 17, 19]

HOUSEHOLDS = ["Santos", "Reyes", "Dela Cruz", "Bautista", "Garcia",
              "Mendoza", "Villanueva", "Ramos", "Aquino", "Castillo"]

CROPS = ["pechay", "kangkong", "talong", "okra", "sitaw",
         "ampalaya", "kamatis", "upo", "kalabasa", "mustasa"]


def make_messy_csv(student_number, filename):
    """GIVEN - do not change.
    Writes your personal messy harvest file named filename and returns
    the list of lines that were written (without the newline characters)."""
    last4 = student_number[-4:]
    t = int(last4)
    start = t % 20
    step = STEPS[(t // 20) % 8]
    gap = 1 + (t // 10) % 9
    lines = ["id,household,crop,qty"]
    for i in range(10):
        lines.append(ROW_BANK[(start + i * step) % 20])
        if i + 1 == gap:
            lines.append("")
    lines.append("s" + last4 + "," + HOUSEHOLDS[int(last4[0])].upper() + ","
                 + CROPS[int(last4[1])] + "," + last4[3])
    lines.append("   ")
    lines.append("S" + last4 + ", " + HOUSEHOLDS[int(last4[2])].lower() + " ,"
                 + CROPS[int(last4[2])].upper() + "," + last4[2])
    f = open(filename, "w")
    for line in lines:
        f.write(line + "\n")
    f.close()
    return lines


# ---------------------------------------------------------------------
# THE EIGHT REQUIRED FUNCTIONS (keep these names and parameters)
# ---------------------------------------------------------------------
def read_lines(filename):
    """Open the file named filename, and return a list of ALL its lines,
    in order (blank lines too). Remove only the end-of-line characters
    ("\\n", and "\\r" if there is one) from each line; keep the spaces.
    Example: a file with the 3 lines "id,qty", "A1,4", "" gives
    ["id,qty", "A1,4", ""]."""
    fileHandle = open(filename, "r")
    rows = fileHandle.readlines()
    fileHandle.close()

    read_line_list =[]
    for line in rows:
        while len(line) > 0 and (line[-1] == "\n" or line[-1] == "\r"):
            line = line[:-1]
        read_line_list.append(line)

    print("read_lines function - finished")
    #returns the list of all lines
    return read_line_list


def clean_fields(line):
    """Split line at the commas and strip the spaces around every field.
    If there are exactly 4 fields, also: id (field 0) in UPPERCASE,
    household (field 1) in Title Case with ONE space between its words,
    crop (field 2) in lowercase. qty (field 3) stays a string.
    Return the list of fields.
    Example: clean_fields(" h02 , dela  CRUZ , Kangkong , 8") returns
    ["H02", "Dela Cruz", "kangkong", "8"]."""
    field = line.split(",")
    for i in range(len(field)):
        field[i] = field[i].strip()
    if len(field) == 4:
        for i in range(4):
            if i == 0:
                field[i] = field[i].upper()
            elif i == 1:
                field[i] = field[i].title()
                field[i] = field[i].split()
                field[i] = " ".join(field[i])
            if i == 2:
                field[i] = field[i].lower()
    return field


def row_problem(fields, seen):
    """fields is a list returned by clean_fields. seen is a dictionary
    whose keys are the ids already accepted. Return the FIRST problem
    found, checking in this order:
        "wrong field count"  (not exactly 4 fields)
        "missing field"      (a field is empty)
        "bad number"         (qty is not made of digits only, or is 0)
        "duplicate id"       (the id is already a key of seen)
    Return "" if the row has no problem."""
    if len(fields) != 4:
        return "wrong field count"
    else:
        if fields[0] == "" or fields[1] == "" or fields[2] == "" or fields[3] == "":
            return "missing field"
        else:
            if fields[3].isdigit():
                if int(fields[3]) <= 0:
                    return "bad number"
            elif not fields[3].isdigit():
                return "bad number"
            if fields[0] in seen:
                return "duplicate id"
    return ""


def load_records(lines):
    """lines is the list returned by read_lines. Skip lines[0] (the header).
    For every other line: a line that is empty after strip() is a
    "blank line" problem; otherwise clean it with clean_fields and check
    it with row_problem. Return a tuple (records, problems):
      records  - a list of dictionaries, one per accepted row, in file
                 order, with the keys "id", "household", "crop", "qty"
                 (qty is an int)
      problems - a dictionary {problem: number of lines with it}
    Example record: {"id": "H11", "household": "Dela Cruz",
                     "crop": "kangkong", "qty": 9}"""
    problem = ""
    seen = {}
    records = []
    problems = {
        "wrong_field_count": 0,
        "missing_field": 0,
        "bad_number": 0,
        "duplicate_id": 0,
        "blank_line": 0
    }
    for line in lines[1:]:
        line = line.strip()
        if not line: 
            problems["blank_line"] += 1
        else:
            line = clean_fields(line)
            problem = row_problem(line, seen)
            if problem == "wrong field count":
                problems["wrong_field_count"] += 1

            elif problem == "missing field":
                problems["missing_field"] += 1

            elif problem == "bad number":
                problems["bad_number"] += 1

            elif problem == "duplicate id":
                problems["duplicate_id"] += 1

            elif problem == "":
                seen[line[0]] = True
                record = {"id": line[0], "household": line[1], "crop": line[2], "qty": int(line[3])}
                records.append(record)
                
            
    return records, problems


def total_by(records, field):
    """Return a dictionary {value of field: total qty of the records with
    that value}. Example: total_by(records, "crop") -> {"okra": 5, ...}"""
    total = {}
    for line in records:
        if line[field] in total:
            total[line[field]] += line["qty"]
        else:
            total[line[field]]= line["qty"]
    return total


def count_by(records, field):
    """Return a dictionary {value of field: number of records with that
    value}. Example: count_by(records, "household") -> {"Garcia": 1, ...}"""
    total = {}
    for line in records:
        if line[field] in total:
            total[line[field]] += 1
        else:
            total[line[field]] = 1
    return total

def top_item(table):
    """table is a dictionary whose values are numbers. Return the
    (key, value) tuple with the highest value. If several keys tie, return
    the one whose key comes first alphabetically. Return ("", 0) if table
    is empty."""
    if not table:
        return ("", 0)
    else:
        highest_key = ""
        highest_value = None

        for key in table:
            value = table[key]

            if highest_value is None or highest_value < value:
                    highest_value = value
                    highest_key = key

            elif highest_value == value:
                if highest_key > key:
                    highest_key = key

        return highest_key, highest_value

def write_clean(records, filename):
    """Write the cleaned file: the header line id,household,crop,qty, then
    one line per record in the same order (for example H11,Dela Cruz,kangkong,9).
    Every line ends with "\\n". Return the number of lines written,
    header included."""
    # TODO
    lines = ["id,household,crop,qty"]
    for record in records:
        line = record["id"] + "," + record["household"] + "," + record["crop"] + "," + str(record["qty"])
        lines.append(line)

    f = open(filename, "w")

    for line in lines:
        f.write(line + "\n")
    f.close()
    return len(lines)


# ---------------------------------------------------------------------
# INPUT (given - do not change)
# input() has NO prompt text on purpose: the autograder reads the output.
# ---------------------------------------------------------------------
student_number = input()        # text, for example 2026-12345
t = int(student_number[-4:])
messy_name = "harvest_" + student_number[-4:] + ".csv"
clean_name = "harvest_" + student_number[-4:] + "_clean.csv"
make_messy_csv(student_number, messy_name)

# ---------------------------------------------------------------------
# P1 - Read and load your messy file
# ---------------------------------------------------------------------
lines = read_lines(messy_name)
records, problems = load_records(lines)
# ---------------------------------------------------------------------
# P2 - Summaries (use loops; sum(), max() and min() are not allowed)
# ---------------------------------------------------------------------
rejected = 0
for problem in problems:
    rejected += problems[problem]

total_qty = 0
for record in records:
    total_qty+= record["qty"]

crop_totals = total_by(records, "crop")
house_counts = count_by(records, "household")

top_crop = top_item(crop_totals)
busiest = top_item(house_counts)
# ---------------------------------------------------------------------
# P3 - Write the cleaned file and build the check code
# ---------------------------------------------------------------------

clean_lines = write_clean(records, clean_name)
check = top_crop[0][:3].upper() + "-" + str(len(records)) + "-" + str(rejected) + "-" + str(total_qty)
# ---------------------------------------------------------------------
# OUTPUT (given - do not change these 11 lines)
# ---------------------------------------------------------------------
print("t:", t)
print("lines:", len(lines))
print("accepted:", len(records))
print("rejected:", rejected)
print("problems:", sorted(problems.items()))
print("crop_totals:", sorted(crop_totals.items()))
print("top_crop:", top_crop)
print("busiest:", busiest)
print("total_qty:", total_qty)
print("clean_lines:", clean_lines)
print("CHECK:", check)
