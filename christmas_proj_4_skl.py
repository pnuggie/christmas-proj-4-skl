import random 

def menu():
    print('''
santa's workshop
    
    1. add a toy
    2. view all toys
    3. search 4 toy
    4. update toy prod
    5. workshop stats
    6. art thou naughty or nice?
    7. yeah bye leave quit exit

    ''')

    menuoption = int(input("which option: "))
    return menuoption

class Toy:
    def __init__(self, name, quantityreq): #req = required
        self.name = name
        self.quantityreq = quantityreq
        self.quantitydone = 0 

    def getstatus(self):
        if self.quantitydone == 0:
            return "not started get to work"
        elif self.quantitydone < self.quantityreq: #maybe i need to learn how to name variables better cus ts confusing me bruh
            return "in progress"
        else:
            return "done/complete!"

    def updatequantityprog(self, amount):
        if amount > 0:
            if self.quantitydone + amount <= self.quantityreq:
                self.quantitydone += amount
                print("production updated")
            else:
                print("you cant produce more than required ffs")
        else:
            print("pls enter a positive quantity")

    def display(self):
        print(f"{self.name} | done: {self.quantitydone}/{self.quantityreq} | status: {self.getstatus()}\n")

toys = []

def addtoy():
    name = input("new toy name: ")
    qty = int(input("quantity required: "))
    
    newtoy = Toy(name, qty)
    toys.append(newtoy)
    print(f"{name} added to the workshop wahay")

def viewtoys():
    if len(toys) == 0:
        print("no toys in the workshop yet!")
    else:
        print("\ncurrent workshop toys: \n")
        for i, toy in enumerate(toys, start=1): # just discovered this im spamming i love it!! #enumerate4ever
            print(f"{i}.", end=" ")
            toy.display()

def search4toy():
    search = input("which toy r u looking for: ")
    found = False
    
    for toy in toys:
        if toy.name.lower() == search.lower():
            print("\nfound it!:")
            toy.display()
            found = True
            break     
    if not found:
        print("couldn't find that toy in the workshop. :( maybe add it?")

def updatetoy():
    search = input("which toy do u want to update: ")
    found = False

    for toy in toys:
        if toy.name.lower() == search.lower():
            amount = int(input("how many more were made: ")) #this is why amount is important
            toy.updatequantityprog(amount) # this is still semi confusing but its ok
            found = True
            break
    if not found:
        print("couldnt find it in da workshop :( maybe add it?")

def workshopstats():
    if len(toys) == 0:
        print("no toys in the workshop yet to calculate stats! add some fricking toys duude")
        return

    totalreq = 0
    totaldone = 0
    completedtoys = 0

    for toy in toys:
        totalreq += toy.quantityreq  #total = total + toy.quantityreq
        totaldone += toy.quantitydone
        if toy.quantitydone == toy.quantityreq:
            completedtoys += 1

    percent = (totaldone / totalreq) * 100

    print("\nTHE STATS HAVE ARRIEved\n")
    print(f"total toy types: {len(toys)}")
    print(f"fully completed toy types: {completedtoys}/{len(toys)}")
    print(f"total items made: {totaldone}/{totalreq}")
    print(f"overall progress: {percent:.1f}%") #one dp 

def naughtyornice():
    name = input("enter your name...to find out whether...thou...art...naughty...or nice....yeah...")

    hahasillyboingboing = random.choice = (["naughty", "nice"])

    if hahasillyboingboing == "nice":
        print(f"rejoice {name}! thou art on the NICE list. santa shall bring thee gifts! sigma!")
    else:
        print(f"alas {name}...thou art on the NAUGHTY list. you are going to get filled up with coal i mean i mean i mean")

while True:
    choice = menu()
    if choice == 1:
        addtoy()
    elif choice == 2:
        viewtoys()
    elif choice == 3:
        search4toy()
    elif choice == 4:
        updatetoy()
    elif choice == 5:
        workshopstats()
    elif choice == 6:
        naughtyornice()
    elif choice == 7:
        print("bye!")
        break

   
