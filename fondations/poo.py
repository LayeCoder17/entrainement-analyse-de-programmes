class Sac :
    def __init__ (self) :
        self.list =  []

    def ajouter (self, chose) :
        self.list.append(chose)

    def compter (self) :
        return len(self.list)


a = Sac()
b = Sac()
a.ajouter("pomme")
print(a.compter(), b.compter())

class SacPartage:
    contenu = []          # noté ICI, pas dans __init__

    def ajouter(self, chose):
        self.contenu.append(chose)

    def compter(self):
        return len(self.contenu)


# x = SacPartage()
# y = SacPartage()
# x.ajouter("pomme")
# print(x.compter(), y.compter())

Sac.ajouter(a, "pomme")     # on appelle la méthode SUR LA CLASSE
print(a.compter())