from abc import ABC, abstractmethod # importing ABC and abstractmethod from abc
import random # importing the random module

class Player(ABC): # inheriting from ABC so making this an abstraction class
    def __init__(self):
        self.moves = []
        self.position = (0, 0)
        self.path = [self.position]

    def make_move(self):
        move = random.choice(self.moves) # looks at the self.moves list made in the Pawn class using random.choice() and chooses a random item from that list
        x, y = self.position # unpacks self.position into x and y so (0,0) unpacks into x = 0, y = 0
        dx, dy = move # the random position unpacks itself to dx and dy

        self.position = (x + dx, y + dy) # Changes self.positions value to the sum of x + dx and sum of y + dy
        self.path.append(self.position) # Takes the new value of self.position and adds it to self.path list attribute.

        return self.position # Returns new position
    
    @abstractmethod # Creating abstract method that all inheriters/ subclasses have in their class.
    def level_up(self):
        pass

class Pawn(Player):
    def __init__(self):
        super().__init__() # use this to initialize position and path
        self.moves = [
            (0, 1),
            (0, -1),
            (-1, 0),
            (1, 0)
        ]

    # adds new set of moves so character can move diagonally
    def level_up(self):
        self.moves.extend([
            (1, 1),
            (1, -1),
            (-1, 1),
            (-1, -1)
        ])


pawn = Pawn()
print(pawn.position)
pawn.make_move()
print(pawn.position)

pawn.level_up()
print(pawn.moves)

pawn.make_move()
print(pawn.position)