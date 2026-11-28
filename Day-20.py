'''class a:
    def show(self):
        print("this is fun a")
class b(a):
     pass
ref=b()
ref.show()'''

class basicplayer:
    def __init__(self,username):
        self.username=username

def walk(self):     
    print(f"{self.username}is moving forward.")

class warrior(basicplayer):
    def attack(self):
        print("f{self.username}swings a heavy sword")

class paladin(warrior):
    def heal(self):
        print(f"{self.username}uses divine light to heal the party!")
