class Sac :
    def __init__ (self) :
        self.list =  []

    def ajouter (self, chose) :
        self.list.append(chose)

    def compter (self) :
        return len(self.list)


s = Sac()
s.ajouter("pomme")
s.compter()