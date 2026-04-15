"""
Hangman spiel 

Programm sollte in der ausgabe die buchstaben in untestrichen ausgaben und die erratenen buchstabne richtig ausgeben.
"""

def menueabfrage():
    print("Was möchtest du machen: \n 1. Spiel starten \n 2. Beenden")
    return input("Antwort: ")

def menue():
    antwort = menueabfrage()
    if antwort in ("1","Spielen","Start"):
        spielablauf()
    elif antwort in ("2","Beenden","Stop"):
        ""

def eingabeWort():
    print(25*"-","\nBitte gib das zu erratende wort ein: ")
    return input("Wort: ").lower().strip()

def wortvorbereitunglistenerstellen():
    ergebnis = []
    ergebnisklartext = []
    hilfsliste = []
    return ergebnis,ergebnisklartext,hilfsliste

def wortverarbeitung(wort,ergebnis,ergebnisklartext,hilfsliste):
    for i in wort:
        ergebnis.append(str("_"))
        ergebnisklartext.append(str(i))
    print("".join(ergebnis))
    print("".join(ergebnisklartext))
    return ergebnis, ergebnisklartext,hilfsliste
    
def spielvorbereitung(ergebnis):
        y = len(ergebnis)
        y += 5
        x = 0
        return y,x 

def buchstabenabfragen():
    print("Bitte gib deinen versuchs Buchstaben ein: ")    
    return input("Buchstabe: ").lower().strip()

def durchlauf(wort,ergebnis,ergebnisklartext,hilfsliste,y,x):
    while x<y :
        x +=1
        print(f"Zwischenstand {ergebnis}, deine falschen Buchstaben {hilfsliste}, das ist dein {x}. von {y} versuch")
        buchstabe = buchstabenabfragen()
        ergebniszwischen,fehlerliste = wortaufdecken(ergebnis,ergebnisklartext,hilfsliste,buchstabe)
        if ergebniszwischen == ergebnisklartext:
            print(f"Du hast gewonnen \nDas Richtige Wort war {wort} \nDu hast es in {x} versuchen geschafft")
            break
        
def wortaufdecken(ergebnis,ergebnisklartext,hilfsliste,buchstabe):
    if buchstabe in ergebnisklartext:    
        for i, wert in enumerate(ergebnisklartext):
            if wert == buchstabe:
                ergebnis[i] = buchstabe
    else:
        hilfsliste = fehlerlisteerweitern(buchstabe,hilfsliste)        
                
    return ergebnis,hilfsliste

def fehlerlisteerweitern(buchstabe,hilfsliste):
    print("buchstabe nicht richtig")
    hilfsliste.append(buchstabe)
    return hilfsliste

def abfragewortverarbeitung():
    print("\nSind die angegebenen stellen korrekt ?")
    abfrage= input("").strip().lower()
    return abfrage == "ja"

def spielablauf():
    wort = eingabeWort()
    ergebnis,ergebnisklartext,hilfsliste = wortvorbereitunglistenerstellen()
    ergebnis, ergebnisklartext,hilfsliste = wortverarbeitung(wort,ergebnis,ergebnisklartext,hilfsliste)
    if abfragewortverarbeitung():
        print("Spiel wird gestartet\n",25*"-")
        y,x = spielvorbereitung(ergebnis)
        durchlauf(wort,ergebnis,ergebnisklartext,hilfsliste,y,x)
    else:
        print("Spiel wird neu geladen\n",25*"-") 
        spielablauf() 
menue()