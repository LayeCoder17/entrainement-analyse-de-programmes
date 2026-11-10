"""Semaine 1 — la calculette à pile (mini-projet VM-01).

Squelette de départ = celui du manuel (cap/main.pdf, mini-projet VM-01).
Tout le reste est à écrire par toi, exercice par exercice (E1 → E6).

Les tests attendent (voir README.md) :
  - les opcodes : PUSH, POP, ADD, SUB, MUL, DIV, DUP, SWAP, STORE, LOAD, PRINT, HALT
  - run(prog)     → exécute et renvoie la pile finale
  - printed(prog) → exécute et renvoie la liste des sorties de PRINT

Correcteur :
  cd ~/entrainement/fondations && ~/entrainement/.venv/bin/python -m pytest tests/test_semaine1.py
"""

# ---- Opcodes (de simples constantes nommées) ----
PUSH, POP, ADD, SUB, MUL, DIV, PRINT, HALT, DUP, SWAP, STORE, LOAD  = range(12)
# TODO (E3, E4) : ajoute DUP, SWAP, STORE, LOAD — continue la numérotation


class VM:
    def __init__(self, program):
        self.program = program   # la liste d'instructions (le bytecode)
        self.ip = 0              # instruction pointer : « j'en suis là »
        self.stack = []          # la pile de calcul (le brouillon)
        self.vars = {}           # la mémoire des variables (les tiroirs)
        # TODO (E4) : de quoi retenir ce que PRINT a affiché (pour printed())
        # TODO (E6) : un réglage « trace » — ta VM raconte ce qu'elle fait

    # TODO (E5) : pop_safe() — dépiler en refusant une pile vide, avec un
    #             message qui dit ce qui manque. Toutes les branches
    #             ci-dessous l'appelleront au lieu de self.stack.pop().
    #             Les 4 exceptions maison du manuel (exercice 5) :
    #               StackUnderflow, DivisionByZero, UnknownOpcode, UndefinedVariable
    #             ⚠️ test_division_par_zero attend ZeroDivisionError : ton
    #             DivisionByZero doit en HÉRITER, sinon tu casses un test vert.

    def run(self):
        while self.ip < len(self.program):
            # TODO (E6) : si le mode trace est actif, afficher ici l'état
            #             AVANT de décoder. Format du manuel :
            #               f'0x{self.ip:02x} {instr} {self.stack}'
            #             (le trace= arrive en argument de __init__)
            instr = self.program[self.ip]    # FETCH : aller chercher
            op = instr[0]                    # DECODE : quel opcode ?
            self.ip += 1                     # on avance le doigt

            # --- Une branche par opcode (E1 → E4) ---
            if op == PUSH:
                self.stack.append(instr[1])  # EXECUTE
            elif op == ADD:
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a + b)
            # TODO (E1) : HALT — il doit ARRÊTER la boucle, pas juste être reconnu
            elif op == HALT:
                break
            # TODO (E2) : SUB, MUL, DIV — ordre : b = pop() PUIS a = pop()
            elif op == SUB:
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a - b)
            elif op == MUL:
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a * b)
            elif op == DIV:
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a / b)
            # TODO (E3) : DUP, SWAP
            elif op == DUP:
                a = self.stack[-1]  # on regarde le sommet sans dépiler
                self.stack.append(a)  # on empile une copie
            elif op == SWAP:
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(b)
                self.stack.append(a)
            # TODO (E4) : POP manque encore ici (STORE/LOAD sont faits,
            #             PRINT est faux : (PRINT,) n'a pas d'argument)
            elif op == STORE:
                a = self.stack.pop()
                self.vars[instr[1]] = a
            elif op == LOAD:
                a = self.vars[instr[1]]
                self.stack.append(a)
            elif op == PRINT:
                print(self.vars[instr[1]])
                


            else:
                raise ValueError("Opcode inconnu : " + str(op))
        return self.stack


# ---- Les aides attendues par les tests (à écrire — voir README) ----

def run(prog):
    """Exécute prog et renvoie la pile finale."""
    vm = VM(prog)
    return vm.run()



def printed(prog):
    """Exécute prog et renvoie la liste des valeurs affichées par PRINT."""
    # TODO(human) : finir E4.
    #   1) la branche PRINT de VM.run() : elle dépile le sommet (cours, tableau
    #      des opcodes) — et elle doit GARDER ce qu'elle affiche quelque part.
    #   2) le "quelque part" : le TODO (E4) du __init__ t'attend encore.
    #   3) ici : exécuter prog, puis renvoyer cette liste.
    raise NotImplementedError


if __name__ == "__main__":
    # E1 — premier objectif : ceci doit afficher [5]
    print(run([(PUSH, 2), (PUSH, 3), (ADD,), (HALT,)]))
