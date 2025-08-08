import random
def choose():
    words=["electronics","safe","jungle","wizard","soldiers","strawberry","adventure","butterfly","horsepower","brilliant","spacecraft","waterfall","apple","tiger", "flame", "ghost", "blanket", "rainbow", "thunder", "monster", "butterfly", "adventure"]
    randomword=random.choice(words)
    return randomword

def jumbled(word):
    shuffle="".join(random.sample(word,len(word)))
    return shuffle

def thank(player1,player2,p1score,p2score):
    print("Player 1 name:",player1)
    print("Player 2 name:",player2)
    print("Player 1 score:",p1score)
    return "Player 2 score:",p2score
    
def game():
    p1name=input("Enter your player 1 name:")
    p2name=input("Enter your player 2 name:")
    p1score=0
    p2score=0
    turns=0
    while(1):
        picked_word=choose()
        question=jumbled(picked_word)
        if turns%2==0:
            print(f"{p1name} Your jumbled word:",question)
            answer=input(f"Enter your answer {p1name}:")
            if picked_word==answer:
                print(f"Super you have found the answers")
                print("------------------------------------------------------------")
                p1score+=1
                print("Your score is:",p1score)
            else:
                print("Your guess is wrong....")
                print("------------------------------------------------------------")
            exit=int(input("press 1 to continue\n press 0 to end"))
            if exit==0:
                thank(p1name,p2name,p1score,p2score)
                break
        else:
            print(f"{p2name} your jumbled word:",question)
            answer=input(f"Enter your answer {p2name}:")
            if picked_word==answer:
                print(f"Super you have found the answer")
                print("------------------------------------------------------------")
                p2score+=1
            else:
                print("You are wrong....")
                print("------------------------------------------------------------")
            exit=int(input("press 1 to continue\n press 0 to end"))
            if exit==0:
                thank(p1name,p2name,p1score,p2score)
                break
        turns+=1
 
print(game())