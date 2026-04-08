import random

class fruit_quiz:
      def __init__(self):
            self.fruit = {'apple':'red',
                          'banana':'yellow',
                          'orange':'orange',
                          'watermelon':'green'}
            
      def quiz(self):
            while(True):
                  fruit,colour = random.choice(list(self.fruit.items()))
                  print("What is the colour of {}".format(fruit))
                  user_input = input()
                  if(user_input == colour):
                        print("Correct Answer!!!")
                  else:
                        print("Wrong Answer!!!")

                  option = int(input("Enter 0 if you want to continue else enter 1: "))
                  if(option == 1):
                        break
                  
print("Welcome to Fruit Quiz!!!")
fq = fruit_quiz()
fq.quiz()

