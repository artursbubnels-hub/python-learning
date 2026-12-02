your_list = []

for i in range(5):
    word = input("Enter a word: ")
    your_list.append(word)

sentence = " ".join(your_list)

print("Your sentence:", sentence)