import re
# Display the top 5 word count ties in a text file.
print("Welcome to Ties Finder")

file_text = ""
trying_to_get_the_file = True
# Loop to get file
while trying_to_get_the_file:
    file_path = input(
        "Enter the path of a text file that you would like to anaylyze: ")
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            file_text = file.read()
            print("File read successfully")
            # print(file_text)
            trying_to_get_the_file = False
    except OSError:
        print("Cant open this file, enter correct path")

# get the words from the file, while ignoring puncuation and numbers.
file_words = re.findall(r"[a-z']+", file_text.lower())
print(file_words)
# Add words to a dictionary to count them
file_words_count = {}
for i in file_words:
    file_words_count[i] = file_words_count.get(i, 0) + 1

file_words = file_words_count.keys()
# print(file_words_count)
# Find ties with counts, another dictionary wtf am I doing
words_with_count_grouped = {}
for i in file_words:
    count = file_words_count[i]
    words_with_count_grouped[count] = words_with_count_grouped.get(count, []) + [
        i]
# print(words_with_count_grouped)
# Get list of count and sort to get highest
words_counts = list(words_with_count_grouped.keys())
words_counts.sort(reverse=True)

ties_found = 0
words_with_ties = []
for i in words_counts:
    if len(words_with_count_grouped[i]) > 1:
        words_with_ties += [(words_with_count_grouped[i], i)]
if len(words_with_ties) != 0:
    print("The following are the ties in alphabetical order")
    for i in range(min(5, len(words_with_ties))):
        words_with_ties[i][0].sort()
        print(words_with_ties[i])
else:
    print("No ties found")
