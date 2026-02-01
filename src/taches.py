# Task Manager

class Taches:
    def __init__(self):
        self.taches = []
        self.etat = []
    
    def ajouter(self, nom):
        self.taches.append(nom)
        self.etat.append(False)

    def is_id_valid(self, id):
        if 0 <= id < len(self.etat):
            return True
        else:
          print("Invalid ID")
          return False

    def terminer(self, id):
        if self.is_id_valid(id) :
            self.etat[id] = True   
        print(f"Task '{self.taches[id]}' completed") 

    def modifier(self, id, nouveau_nom):
        if self.is_id_valid(id) :
            print(f"Modification: '{self.taches[id]}' → '{nouveau_nom}'")
            self.taches[id] = nouveau_nom

    def afficher(self):
        print("\n           HERE IS YOUR TASK LIST TO COMPLETE: ")
        for i, t in enumerate(self.taches):
            if self.etat[i] == False:
                statut = "To do"
            else:
                statut = "Completed"
            print(f"{i} -> {t}: {statut}")

    def supprimer(self, id):
        if self.is_id_valid(id):
            print(f"Task '{self.taches[id]}' deleted")
            del self.taches[id]
            del self.etat[id]

tach = Taches()

print("""Available commands: 
+ : Add a task to the manager 
- : Mark a task as completed
a : Display the task list
s : Delete a task from the manager
m : Modify or change a task name
q : Quit the manager""")                

print() # or print(\n) allows to skip a line
while True:
    cmd = input("Enter a command: ")

    if cmd == "+":
        b = input("Enter the task name: ")
        tach.ajouter(b)
        tach.afficher()

    elif cmd == "-":
        i = int(input("Enter the id of the task you want to mark as completed: "))
        tach.terminer(i)
        tach.afficher()

    elif cmd == "a":
        tach.afficher()

    elif cmd == "s":
        s = int(input("Enter the id of the task to delete: "))
        tach.supprimer(s)
        tach.afficher()

    elif cmd == "m":
        index = int(input("Enter the id of the task to modify: "))
        nom = input("Enter the new task name: ")
        tach.modifier(index, nom)
        tach.afficher()

    elif cmd == "q":
        break
    
    else:
        print("\nInvalid command\n"
              "Please enter a valid command from those proposed")
