import matplotlib.pyplot as plt
with open('Deepseek.txt', 'r') as file:
    content = file.read()

words=content.split()
wordfreq={}

for word in words:
    word=word.lower().strip(".,;:'\"(){}[]|-")
    if word in wordfreq:
        wordfreq[word]+=1
    else:
        wordfreq[word] = 1

stopwords = {
    'the', 'and', 'to', 'of', 'a', 'in', 'is', 'an'
}

filt_wordfreq={word: freq for word, freq in wordfreq.items() if word not in stopwords}

top5=sorted(filt_wordfreq.items(), key=lambda x:x[1], reverse=True)[:5]
for word, freq in top5:
    print(word, ": ", freq)

words_top, freqs_top = zip(*top5)
plt.bar(words_top, freqs_top)
plt.xlabel("Words.")
plt.ylabel("Frequency.")
plt.title("Top 5 most used words in the text file.")
plt.tight_layout()
plt.show()