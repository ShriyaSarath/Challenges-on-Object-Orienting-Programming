class flashcard:
    def __init__(self,word,meaning):
        self.word = word
        self.meaning = meaning

    def __str__(self):
        return self.word + '('+self.meaning+')'
    
flash = []
print("Welcome to flash card application")

while(True):
    word = input("Enter the word you want to add to the flashcard: ")
    meaning = input("Enter the meaning of the word: ")

    flash.append(flashcard(word,meaning))
    option = int(input("Enter 0 if you want to continue else 1"))
    if(option == 1):
        break
print("\nYour flash cards: ")
for i in flash:
    print(">",i)

