harvest = {}

fileHandle = open("harvest_1080.csv", "r")
rows = fileHandle.readlines()
fileHandle.close()

# for line in rows:
#     line = line.strip()
#     row = line.split(",")
#     if(len(row) == 4):
#         harvest_id,household,crop,qty = row[0].strip(), row[1].strip(), row[2].strip(), row[3].strip()
#         harvest[harvest_id] = [household,crop,qty]
#         print(harvest[harvest_id])
# find = input("Enter ID: ")
# if find in harvest:
#     print(harvest[find])

#==============================================================================
# read_lines
read_line_list =[]
for line in rows:
    line = line.strip()
    row = line.split(",")
    read_line_list.append(row)

print("read_lines function - finished")
print(read_line_list)
print("===============================")
#==============================================================================
#cleaned_list
cleaned_list=[]
for line in read_line_list:
    if len(line) == 4:
        print(line)
print("cleaned_list function - finished")
print(cleaned_list)
#==============================================================================

#



    
