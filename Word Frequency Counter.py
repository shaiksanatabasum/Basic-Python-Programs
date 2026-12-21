paragraph = input("Enter a paragraph: ")
words = paragraph.split()
frequency = {}
for word in words:
    word = word.strip(".,!?")
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1
print("\nWord Frequency:")
for word, count in frequency.items():
    print(word, ":", count)
    
 Output:
Enter a paragraph:
Python is easy. Python is useful.

Word Frequency:
Python : 2
is : 2
easy : 1
useful : 1