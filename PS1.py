import matplotlib.pyplot as plt
with open('social_media.txt', 'r') as file:
    content = file.read()
    # print("Entire file content:")
    # print(content)

words=content.split()
wordfreq={}

for word in words:
    word=word.lower().strip(".,;:'\"(){}[]")
    if word in wordfreq:
        wordfreq[word]+=1
    else:
        wordfreq[word] = 1

# print("Frequencies: ")
# for word, freq in wordfreq.items():
#     print(word, ": ", freq)

top10=sorted(wordfreq.items(), key=lambda x:x[1], reverse=True)[:10]
for word, freq in top10:
    print(word, ": ", freq)

words_top, freqs_top = zip(*top10) #zip(*top10) unpacks the pairs of words and frequencies into two lists (words_top and freqs_top).
# plt.figure(figsize=(10, 6)) # Defines the ratio of the figure.
plt.bar(words_top, freqs_top)
plt.xlabel("Words.")
plt.ylabel("Frequency.")
plt.title("Top 10 most used words in the text file.")
# plt.xticks(rotation=45) # rotates x labels.
plt.tight_layout() # adjusts spacing to fit everything.
plt.show()