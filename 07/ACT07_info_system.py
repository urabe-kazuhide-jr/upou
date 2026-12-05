# CMSC 202 ACT-07: File-Based Info Mini-System
# ACT07_info_system.py - starter file
#
# Student number: ____________   Name: ______________________
#
# This is your FRIENDLY program. Use friendly prompts and messages here.
# You may copy your eight functions from act07_solution.py (or write them
# here first and copy them there). Document every function: what it
# receives and what it returns. Follow the allowed constructs in the
# handout: dictionaries and open() are allowed; no import (so no csv
# module), .count(), max(), min(), sum(), lambda, comprehensions, one-line
# conditionals, sets, global, or try/except.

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
        line = line.strip()
        row = line.split(",")
        read_line_list.append(row)

    print("read_lines function - finished")

    return read_line_list


def clean_fields(line):
    """Split line at the commas and strip the spaces around every field.
    If there are exactly 4 fields, also: id (field 0) in UPPERCASE,
    household (field 1) in Title Case with ONE space between its words,
    crop (field 2) in lowercase. qty (field 3) stays a string.
    Return the list of fields.
    Example: clean_fields(" h02 , dela  CRUZ , Kangkong , 8") returns
    ["H02", "Dela Cruz", "kangkong", "8"]."""
    # TODO
    return []


def row_problem(fields, seen):
    """fields is a list returned by clean_fields. seen is a dictionary
    whose keys are the ids already accepted. Return the FIRST problem
    found, checking in this order:
        "wrong field count"  (not exactly 4 fields)
        "missing field"      (a field is empty)
        "bad number"         (qty is not made of digits only, or is 0)
        "duplicate id"       (the id is already a key of seen)
    Return "" if the row has no problem."""
    # TODO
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
    # TODO
    return [], {}


def total_by(records, field):
    """Return a dictionary {value of field: total qty of the records with
    that value}. Example: total_by(records, "crop") -> {"okra": 5, ...}"""
    # TODO
    return {}


def count_by(records, field):
    """Return a dictionary {value of field: number of records with that
    value}. Example: count_by(records, "household") -> {"Garcia": 1, ...}"""
    # TODO
    return {}


def top_item(table):
    """table is a dictionary whose values are numbers. Return the
    (key, value) tuple with the highest value. If several keys tie, return
    the one whose key comes first alphabetically. Return ("", 0) if table
    is empty."""
    # TODO
    return ("", 0)


def write_clean(records, filename):
    """Write the cleaned file: the header line id,household,crop,qty, then
    one line per record in the same order (for example H11,Dela Cruz,kangkong,9).
    Every line ends with "\\n". Return the number of lines written,
    header included."""
    # TODO
    return 0


# ---------------------------------------------------------------------
# YOUR HELPER FUNCTIONS (for example: check the student number format,
# build the report lines, save the cleaned file and the report file)
# ---------------------------------------------------------------------
# TODO


# ---------------------------------------------------------------------
# MAIN PROGRAM
# ---------------------------------------------------------------------
# TODO 1: ask for the student number; re-ask until it looks like YYYY-NNNNN
# TODO 2: call make_messy_csv to create harvest_NNNN.csv (NNNN = last 4 digits)
# TODO 3: read and load the file (read_lines, load_records)
# TODO 4: print the cleaning report: accepted records, rejected lines and
#         each problem with its count, the crop totals (alphabetical), the
#         top crop, the busiest household, the total harvest, the check code
# TODO 5: write harvest_NNNN_clean.csv (write_clean) and the same report to
#         harvest_NNNN_report.txt
# TODO 6: menu loop: [1] look up a crop  [2] look up a household
#         [3] add a record (use the same cleaning and checking rules)
#         [4] save and quit (write both files again, then say goodbye)
