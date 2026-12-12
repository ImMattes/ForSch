sentence = "I dOnT kNoW".strip()
print(sentence)

sentence_2 = sentence.lower()
print(sentence_2)

sentence_3 = sentence.upper()
print(sentence_3)

sentence_4 = sentence.replace("I", "whatever")
print(sentence_4)

sentence_5 = sentence.split()
print(sentence_5)

sentence_6 = sentence.count(" ")
print(sentence_6)

word = input("Enter a word to search for:").lower()

while word not in sentence_2.split():
    word = input("Enter a word that is in the sentence!").lower()

sentence_7 = sentence_2.find(word)
print(sentence_7)

sentence_8 = " ".join(sentence_5)
print(sentence_8)

print('')
print(f"Original sentence: {sentence}, lowered sentence: {sentence_2}, uppered sentence: {sentence_3} and so on...")
print('')