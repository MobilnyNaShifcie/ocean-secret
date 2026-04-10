class Poldek:
    def __init__(self, kolor):
        self.kolor = kolor
        self.ilosc_paliwa = 10
        self.spalanie_na_100 = 12

    def zasieg(self):
        zasieg = self.ilosc_paliwa * 100 / self.spalanie_na_100
        return zasieg


    def hamuj (self):
        pass
poldek = Poldek('czerwony')
poldek2 = Poldek('zielony')
print(poldek.zasieg())


