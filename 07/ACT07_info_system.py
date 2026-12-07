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
    # DONE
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
    # DONE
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
    # DONE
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
    # DONE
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
    # DONE    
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
# YOUR HELPER FUNCTIONS (for example: check the student number format,
# build the report lines, save the cleaned file and the report file)
# ---------------------------------------------------------------------
# DONE

def get_student_number():
    """Ask for and return a valid student number"""
    student_number = input("Enter your student number (YYYY-NNNNN): ").strip()
    while len(student_number) != 10 or student_number[4] != "-" or \
            not (student_number[:4] + student_number[5:]).isdigit():
        print("That does not look like a student number. Example: 2026-12345")
        student_number = input("Enter your student number (YYYY-NNNNN): ").strip()
    return student_number

def build_report(records, problems):
    """Receive records and problems, return a list of report stringss"""
    report = []
    accepted = len(records)
    rejected = 0

    for key in problems:
        rejected += problems[key]

    report.append("Accepted: " + str(accepted))
    report.append("rejected: " + str(rejected))

    for key in problems:
        line = key + ": " + str(problems[key])
        report.append(line)

    crop_totals = total_by(records, "crop")
    sorted_crops = sorted(crop_totals)

    report.append("Crop totals:")

    for key in sorted_crops:
        line = key + ": " + str(crop_totals[key])
        report.append(line)

    top_crop, top_qty = top_item(crop_totals)
    line = "Top crop: " + top_crop + " (" + str(top_qty) + ")"
    report.append(line)

    household_counts = count_by(records, "household")
    top_household, top_count = top_item(household_counts)
    line = "Busiest household: " + top_household + " (" + str(top_count) + ")"
    report.append(line)

    total_harvest = 0

    for record in records:
        total_harvest += record["qty"]

    report.append("Total harvest: "+ str(total_harvest))

    return report


def write_report(report, filename):
    """write report lines to a named file and return nothing"""
    f = open(filename, "w")
    for line in report:
        f.write(line + "\n")
    f.close()


def show_menu():
    """Display menu and return choice"""
    print("HARVEST INFORMATION")
    print("[1] Look up a crop")
    print("[2] Look up a household")
    print("[3] Add a record")
    print("[4] save and quit")

    choice = input("Enter your choice: ").strip()
    return choice

def lookup_crop(records):
    """receive records and display crop info, return nothing"""
    crop = input("Enter crop name: ").strip().lower()

    crop_totals = total_by(records, "crop")
    crop_counts = count_by(records, "crop")

    if crop in crop_totals:
        print("Crop: " + crop)
        print("Total qty: " + str(crop_totals[crop]))
        print("Records: " + str(crop_counts[crop]))
    else:
        print("Crop not found")

def lookup_household(records):
    """receive records and display household info, return nothing"""
    household = input("Household name: ").strip().title()
    household = " ".join(household.split())

    household_totals = total_by(records, "household")
    household_counts = count_by(records, "household")

    if household in household_totals:
        print("Household: " + household)
        print("Total qty: " + str(household_totals[household]))
        print("Records: " + str(household_counts[household]))
    else:
        print("Household not found")


def add_record(records):
    """receive records and append a valid new record, return nothing"""
    seen = {}

    for record in records:
        seen[record["id"]] = True

    harvest_id = input("Enter harvest ID: ")
    household = input("Enter household: ")
    crop = input("Enter crop: ")
    qty = input("Enter quantity: ")

    line = harvest_id + "," + household + "," + crop + "," + qty

    fields = clean_fields(line)
    problem = row_problem(fields, seen)

    if problem != "":
        print("Record rejected: " + problem)
    else:
        record = {"id": fields[0],"household": fields[1],"crop": fields[2],"qty": int(fields[3])}
        records.append(record)
        print("Record added!")
# ---------------------------------------------------------------------
# MAIN PROGRAM
# ---------------------------------------------------------------------
# DONE 1: ask for the student number; re-ask until it looks like YYYY-NNNNN
student_number = get_student_number()
# DONE 2: call make_messy_csv to create harvest_NNNN.csv (NNNN = last 4 digits)
filename = "harvest_" + student_number[-4:] + ".csv"
lines = make_messy_csv(student_number, filename)
# DONE 3: read and load the file (read_lines, load_records)
read_line_list = read_lines(filename)
records, problems = load_records(read_line_list)
# DONE 4: print the cleaning report: accepted records, rejected lines and
#         each problem with its count, the crop totals (alphabetical), the
#         top crop, the busiest household, the total harvest, the check code
report = build_report(records, problems)

for line in report:
    print(line)
# DONE 5: write harvest_NNNN_clean.csv (write_clean) and the same report to
#         harvest_NNNN_report.txt

clean_filename = "harvest_" + student_number[-4:] + "_clean.csv"
report_filename = "harvest_" + student_number[-4:] + "_report.txt"

write_clean(records, clean_filename)
write_report(report, report_filename)
# DONE 6: menu loop: [1] look up a crop  [2] look up a household
#         [3] add a record (use the same cleaning and checking rules)
#         [4] save and quit (write both files again, then say goodbye)

running = True

while running:
    choice = show_menu()

    if choice == "1":
        lookup_crop(records)
    elif choice == "2":
        lookup_household(records)
    elif choice == "3":
        add_record(records)
    elif choice == "4":
        write_clean(records, clean_filename)

        report = build_report(records, problems)
        write_report(report, report_filename)

        print("Files saved!")
        print("Thank you!")

        running = False
    else:
        print("Invalid choice. Please try again.")
