import re
from collections import defaultdict

# Input and output file names
input_file = "Logical_Assignment.txt"
output_file = "word_count.txt"

word_count = defaultdict(int)


with open(input_file, "r", encoding="utf-8") as file:
    for line in file:
    
        words = re.findall(r'\b\w+\b', line.lower())
        
        for word in words:
            word_count[word] += 1


with open(output_file, "w", encoding="utf-8") as file:
    for word, count in sorted(word_count.items()):
        file.write(f"{word} : {count}\n")

print("Word frequency count completed successfully!")
