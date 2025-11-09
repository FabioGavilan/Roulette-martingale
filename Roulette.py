import time
t0 = time.time()
import numpy as np
import random as rng
import matplotlib.pyplot as plt

# plt.xkcd()

class Roulette():
    def __init__(self):
        self.getallen = list(range(1, 36+1)) #van 1 tot 36
        self.roulette_wheel = {0: [0, "groen","(on)even"]} #is een dictionary

        for getal in self.getallen:
            if 1 <= getal <= 12:
                twelfth = "1st12"
            elif 12 < getal <= 24:
                twelfth = "2nd12"
            else:
                twelfth = "3rd12"
                
            if getal % 2 == 0: #geval van even
                self.roulette_wheel[getal] = [getal, "zwart", "even", twelfth]
            else:
                self.roulette_wheel[getal] = [getal, "rood", "oneven", twelfth]

        #print(self.roulette_wheel)
        # Je gaat ook nog de 1/5de kans willen toevoegen.

    def rgb(self, kleur):
        kleur = kleur.lower().replace(" ", "")
        if kleur in "zwart":
            return (0,0,0)
        elif kleur in "rood":
            return (255,0,0)
        elif kleur in "groen":
            return (0,255,0)
        else:
            print("Misschien heb je het verkeerd geschreven\nMaar bro dat is geen kleur in de roulette")

    def spinWheel(self):
        rgn = rng.randint(0, 36)
        #print(self.roulette_wheel[rgn])
        return self.roulette_wheel[rgn]


    def terugwinst(self, keuze): #deze had ik graag private gemaakt
        odds = 0 #standaard voor mocht er iets verkeerds gebeuren ofzo.
        if isinstance(keuze, str):
            if keuze in "rood" or "oneven" or "even" or "zwart":
                odds = 2
            elif keuze in "1st12" or "2nd12" or "3rd12":
                odds = 3
            else:
                print("dat is geen geldige keuze")
        elif isinstance(keuze, int):
            odds = 36
        return odds
        
    def gewonnen(self, keuze, beland):
        for eigenschap in beland:
            if keuze == eigenschap:
                return True
        return False
        
    def bet(self, keuze, inzet): #later ook nog de 1/3de kans enzo toevoegen!
        keuze = keuze.lower().replace(" ", "")
        odds = self.terugwinst(keuze)
            
        beland = self.spinWheel()
        if self.gewonnen(keuze, beland):
            res = {"win or loss" : "gewonnen" , "winst" : inzet*odds - inzet} # - inzet zogezegd daje er eerst voor betaalt
        else:
            res = {"win or loss" : "verloren", "winst" : -inzet}
        return res

class Wallet():
    def __init__(self, money):
        self.money = money
        
    def amount(self):
        return self.money
    """
    def plotMyWallet(self, wallet_over_time, show = False):
        fig = plt.figure(1)
        plt.cla() #moet erbij zodatde live grafiek niet steed van kleur veranderd
        plt.plot(wallet_over_time)
        plt.grid
        if show:
            fig.show()
        else:
            return fig
    """ #deze ga ik waarschijnlijk niet gebruiken
class Strategie(Roulette):
    def __init__(self, money, keuze, inzet = 1, aantal_inzetten = 100_000, wallet_over_time = None):
        super().__init__()
    
        self.money = money
        self.keuze = keuze.replace(" ", "").lower()
        self.inzet = inzet
        self.aantal_inzetten = aantal_inzetten
        self.wallet_over_time = [] if wallet_over_time is None else wallet_over_time
        self.gestopt = 0 #wanneer word je blut?
    def dalembert(self):
        max_list_size = 1_000
        gewonnen = 0
        verloren = 0
        """
        plt.ion() # hier gaje de real time graph doen met de canvas.draw() methode 

        figure, ax = plt.subplots(figsize=(8,6))
        x_as = np.linspace(self.money-1_000, self.money +1_000, max_list_size)
        y_as = np.linspace(0, self.money+self.aantal_inzetten, max_list_size)
        line1, = ax.plot(x_as, y_as)
        plt.title("D'Alembert verloop")
        plt.xlabel("Aantal keer ingezet", fontsize = 18)
        plt.ylabel("huidige geld", fontsize = 18)
        """ #deze dingen werden gecancelled, zoek nog eens op hoe zo een dynamic plot werkt, want deze was wel een kleine fail
        result = self.bet(self.keuze, self.inzet)
        reset = self.inzet
        for iteration in range(self.aantal_inzetten):
            if self.money > 0:
                """
                line1.set_xdata(x_as)    #[x+iteration for x in x_as])

                if len(self.wallet_over_time) < max_list_size:
                    temp = self.wallet_over_time[:]
                    temp.extend([0]*(max_list_size-len(self.wallet_over_time)))
                    line1.set_ydata(temp)
                    del temp
                else:
                    line1.set_ydata(self.wallet_over_time)
                figure.canvas.draw()
                figure.canvas.flush_events()
                #time.sleep(0.1)
                """
                #self.wallet_over_time.append(self.money) #deze neemt wss veel tijd in beslag, dus delete elementen waar nodig
                self.money += result["winst"]
                if result["win or loss"] == "gewonnen":
                    gewonnen += 1
                    self.inzet = reset
                    result = self.bet(self.keuze, self.inzet) 
                else:
                    self.wallet_over_time.append(self.money) #enkel hier in de hoop dat het minder geheugen gebruikt
                    verloren += 1
                    self.inzet *= 2
                    result = self.bet(self.keuze, self.inzet)
                iteration += 1
                #if len(self.wallet_over_time) > max_list_size: #deze geeft dus de aantal elementen die de lijst kan hebben
                 #   del self.wallet_over_time[0] #om te voorkomen dat de lijst te lang zijn en het is ok, want we gaan een live data grafiek maken.
                
                if iteration % 10_000 == 0 and iteration != 0:
                    print(f"processing: iteration {iteration}")
            else:
                self.gestopt = iteration
                break
        self.gestopt = self.aantal_inzetten
        self.wallet_over_time.append(self.money) #in het geval je op het einde een keilucky streak had
        #mss schrijf je wat er in de main method staat hier ooit eens uit.
        totaal = gewonnen + verloren 
        print("\nProcent:\ngewonnen: {:.2g}%\nverloren: {:.2g}%".format(gewonnen/totaal*100, verloren/totaal*100))

        
                
        
def main():
    wallet = Wallet(50_000)
    money = wallet.amount()
    
    roulette = Roulette()
    roulette.spinWheel()
    #print(roulette.spinWheel())
    gewonnen = 0
    verloren = 0
    #totaal = 100_000_000 #deze is dus 51% versus 49% damn, huis wint altijd!
    keuze = "even"
    inzet = 1
    
    #result = roulette.bet(keuze, inzet)
    wallet_over_time = np.array([])

    aantal_inzetten = 5_000_000
    strategie = Strategie(money, keuze, inzet, aantal_inzetten)
    strategie.dalembert()

    #deze tijdelijk tot als je dynamische plot kan
    x_as = np.linspace(0, strategie.gestopt, len(strategie.wallet_over_time))
    fig = plt.figure()
    plt.plot(x_as, strategie.wallet_over_time)
    plt.grid()
    fig.show()
     #vreemde bug dat het soms gewoon een rechte naar boven geeft?
    
if __name__ == "__main__":
    main()


    t1 = time.time()
    print("\ntime: {:.4f}s".format(t1-t0))
    
    input("press ENTER to exit")
