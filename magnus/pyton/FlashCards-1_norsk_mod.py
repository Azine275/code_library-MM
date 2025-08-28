import random

def toList(inputt):
    out = []
    for l in inputt:
        out.append(l)
    return out

def dyselexiCheck (riktig, inputt):
    nommer = 0
    length = len(riktig)


    
    for a in range (length):
        if a <= len(toList(inputt))-1:
            if toList(riktig[a]) == toList(inputt[a]):
                nommer += 1

    print("                                        ",nommer/length)
    if nommer/length <= 0.5:
        return False
    else:
        return True





svaret = "i"
svar = "i"
mange = -1
for i in range (40):

    

    for g in range (3):
        numb = random.randint(1,12)
        print(numb)
        
        

    if dyselexiCheck(svaret, svar) :
        print(svar,""" stavinga er minst 50%, riktig :3""")
        mange += 1
    else:
        print(svar," er feil riktig svar er ",svaret)
        mange = 0

    print("mange rikting streak ",mange)

    if numb == 1 :
        svaret = "avsender"
        svar = input("""Personen eller den som sender ut en melding eller informasjon. """)
    
    elif numb == 2:
        svaret = "målgruppe"
        svar = input("""Den eller de som meldingen er ment for. """)
    
    elif numb == 3:
        svaret = "budskap"
        svar = input("""Det innholdet eller den informasjonen som blir formidlet. """)

    elif numb == 4 :
        svaret = "medier"
        svar = input ("""Måtene eller kanalene man bruker for å spre informasjon, som TV, internett eller aviser. """)

    elif numb == 5 :
        svaret = "målrettet"
        svar = input ("""Når noe er tilpasset for å treffe en bestemt gruppe eller person. """)

    elif numb == 6 :
        svaret = "kommunikasjon"
        svar = input("""Utveksling av informasjon mellom mennesker, enten muntlig, skriftlig eller på andre måter. """)

    elif numb == 7 :
        svaret = "teksttrekanten"
        svar = input("En modell som viser sammenhengen mellom avsender, budskap og mottaker. ")
    
    elif numb == 8 :
        svaret = "fagspråk"
        svar = input("Spesielle ord og uttrykk som brukes innenfor et yrke eller fagområde. ")

    elif numb == 9 :
        svaret = "støttespråk"
        svar = input("Språk eller hjelpemidler som brukes for å gjøre det lettere å forstå, spesielt for de som lærer norsk. ")

    elif numb == 10 :
        svaret = "domenetap"
        svar = input("Når et språk slutter å bli brukt i bestemte situasjoner eller sammenhenger. ")
    
    elif numb == 11 :
        svaret = "ordforråd"
        svar = input("Alle de ordene en person kan bruke og forstår. ")

    elif numb == 12 :
        svaret = "maktspråk"
        svar = input("Språk som brukes for å utøve makt eller kontroll, ofte med en autoritativ tone. ")
