import random


class Card:
    def __init__(self,suites,ranks):
        self.suit=suites
        self.rank=ranks
        
    def __str__(self):
        return f"{self.rank['rank']} of {self.suit}"
        
class deck:
    def __init__(self):
        self.cards=[]
        suites= ["Spade","Hearts","Clubs","Diamond"]

        ranks=[{"rank":"A", "value":11},
            {"rank":"2", "value":2},
            {"rank":"3", "value":3},
            {"rank":"4", "value":4},
            {"rank":"5", "value":5},
            {"rank":"6", "value":6},
            {"rank":"7", "value":7},
            {"rank":"8", "value":8},
            {"rank":"9", "value":9},
            {"rank":"10", "value":10},
            {"rank":"J", "value":10},
            {"rank":"Q", "value":10},
            {"rank":"K", "value":10}]
        
        for i in suites:
            for j in ranks:
                self.cards.append(Card(i,j))

    def shuffle(self):
        if len(self.cards)>1:
            random.shuffle(self.cards)

    def deal(self,num):
        cards_dealt=[]

        for i in range(num):
            if len(self.cards)>0:
                card=self.cards.pop()
                cards_dealt.append(card)

        return cards_dealt
        
class Hand:
    def __init__(self,dealer=False):
        self.cards=[]
        self.dealer=dealer
        self.value=0

    def add_card(self,card_list):
        self.cards.extend(card_list)

    def check(self):
        self.value=0
        ace=False

        for i in self.cards:
            value=int(i.rank["value"])
            self.value += value

            if i.rank["rank"]=="A":
                ace=True

        if ace and self.value >21:
            self.value -= 10

        return self.value
    
    def blackjack(self):
        return self.value==21
    
    def display(self,show_dealercards=False):

        print(f'''{"Dealer's" if self.dealer else "Your's"} Hand:''')

        for index,i in enumerate(self.cards):
            if index==0 and self.dealer and not show_dealercards and not self.blackjack():
                print("Hidden")
            else:
                print(i)
               

        if not self.dealer:
            print("Value: ",self.check())
            print()
            print("*"*30)

        print()

class Game:
    def play(self):

        Deck=deck()
        Deck.shuffle()

        player=Hand()
        dealer=Hand(dealer=True)

        for i in range(2):
            player.add_card(Deck.deal(1))
            dealer.add_card(Deck.deal(1))

        print()

        print("*"*30)
        print("Ready to play Buddy")
        print("*"*30)

        player.display()
        dealer.display()

        choice=""
        while player.check()<21 and choice not in ["s","stand"]:

            print("*"*30)
            choice= input("Please choose Hit or Stand: ").lower()
            while choice not in ["s","h","stand","hit"]:
                print("Please enter hit or stand or h/s")
                print()
                break
            if choice in ["h","hit"]:
                player.add_card(Deck.deal(1))
                player.display()


        player_value=player.check()
        dealer_value=dealer.check()

        while dealer_value<17:
            dealer.add_card(Deck.deal(1))
            dealer_value=dealer.check()

        dealer.display(show_dealercards=True)

        print("*"*30)

        print("Final Results")
        print("Your Hand",player_value)
        print("Dealer Hand",dealer_value)

        self.check_winner(player,dealer,True)

    def check_winner(self,player,dealer,game_over=False):
        if not game_over:
            if self.player_value>21:
                print("*"*30)
                print("You Lost ..... Dealer Wins!!!")
                print("*"*30)
                return True
            elif self.dealer_value>21:
                print("*"*30)
                print("You Win!!!...... Dealer Lost")
                print("*"*30)
                return True
            elif player.blackjack() and dealer.blackjack():
                print("*"*30)
                print("It's a TIE!!!..........")
                print("*"*30)
                return True
            elif player.blackjack():
                print("*"*30)
                print("BlackJack !!!!!!!!! You Win.........")
                print("*"*30)
                return True
            elif dealer.blackjack():
                print("*"*30)
                print("You Lost ......... Dealer Has BlacJack")
                print("*"*30)
                return True
            
        else:
            if player.check()<dealer.check():
                print("*"*30)
                print("You Lost!!!!!........ Dealer Win")
                print("*"*30)
            elif player.check()==dealer.check():
                print("*"*30)
                print("It's a TIE!!!!!!!")
                print("*"*30)
            else:
                print("*"*30)
                print("You Win!!!.........")
                print("*"*30)
            return True
        
        return False


Game=Game()
Game.play()

