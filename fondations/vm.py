"""Semaine 1 — la calculette à pile (mini-projet VM-01). REPRISE À ZÉRO (2026-11-14).

L'ancienne version (E1→E3 + STORE/LOAD) reste dans git : commit 9fb5092.

Correcteur :
  cd ~/entrainement/fondations && ../.venv/bin/python -m pytest tests/test_semaine1.py
"""

# ---- Opcodes : de simples numéros avec un nom ----
PUSH, POP, ADD, SUB, MUL, DIV, PRINT, HALT, DUP, SWAP, STORE, LOAD = range(12)


class VM:
    def __init__(self, program):
        self.program = program   # la liste d'instructions (le bytecode)
        self.ip = 0              # instruction pointer : « j'en suis là »
        self.stack = []  # la pile de calcul (le brouillon)
        self.var = {} # les variables (le tiroir à souvenirs)
        self.output= [] # les valeurs de sorties

    def run(self):
        while self.ip < len(self.program):
            instr = self.program[self.ip]    # FETCH : aller chercher l'instruction
            op = instr[0]                    # DECODE : quel opcode ?
            self.ip += 1                     # on avance le doigt

            # EXECUTE : une branche par opcode
            if op == PUSH:
                self.stack.append(instr[1])

            elif op == ADD:
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a + b)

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
                nbr1 = abs(a)
                nbr2 = abs(b)
                if a < 0 and b < 0 or a > 0 and b > 0:
                    self.stack.append(nbr1 // nbr2)
                else:
                    self.stack.append((nbr1 // nbr2)* -1)

            elif op == DUP:
                b = self.stack[-1]
                self.stack.append(b)

            elif op == SWAP:
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(b)
                self.stack.append(a)

            elif op == STORE:
                a = self.stack.pop()
                self.var[instr[1]] = a

            elif op == LOAD:
                a = self.var[instr[1]]
                self.stack.append(a)

            elif op == PRINT:
                self.output.append(self.stack.pop())

            elif op == POP:
                self.stack.pop()

            elif op == HALT:
                break

            else:
                raise ValueError(f"Opcode inconnu : {op}")
        return self.stack


def run(prog):
    """Exécute prog et renvoie la pile finale."""
    return VM(prog).run()


def printed(prog):
    vm = VM(prog)
    vm.run()
    return vm.output


if __name__ == "__main__":
    # Objectif E1 : ceci doit afficher [5]
    print(run([(PUSH, 2), (PUSH, 3), (ADD,), (HALT,)]))
