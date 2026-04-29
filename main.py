class Talaba:
    def __init__(self, ism, kurs, baholar):
        self.ism = ism
        self.kurs = kurs
        self.baholar = baholar

    def malumot(self):
        print(f"Ism: {self.ism}")
        print(f"Kurs: {self.kurs}")
        print(f"Baholar: {self.baholar}")

    def orta_baho(self):
        orta = sum(self.baholar) / len(self.baholar)
        print(f"O‘rtacha baho: {orta}")


t1 = Talaba("Ali", 2, [5, 4, 5, 3])

t1.malumot()
t1.orta_baho()
