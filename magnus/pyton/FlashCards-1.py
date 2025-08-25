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
        if numb == 1:
            if random.randint(1,3) == 3:
                numb = 15
        

    if dyselexiCheck(svaret, svar) :
        print(svar,""" stavinga er minst 50%, riktig :3""")
        mange += 1
    else:
        print(svar," er feil riktig svar er ",svaret)
        mange = 0

    print("mange rikting streak ",mange)

    if numb == 1 :
        svaret = "refleksjon"
        svar = input("""Når en bølge treffer en grense eller et medium og "spretter" tilbake. For eksempel når lydbølger reflekteres fra en vegg, eller lysbølger fra et speil. """)
    
    elif numb == 2:
        svaret = "brytning"
        svar = input(""" Når en bølge går fra ett medium til et annet og endrer hastighet og retning, som når lys går fra luft til vann og bøyer seg. """)
    
    elif numb == 3:
        svaret = "diffraksjon"
        svar = input("""Bølger bøyes rundt hjørner eller gjennom åpninger i hindringer. Et vanlig eksempel er lydbølger som kan høres rundt hjørner. """)

    elif numb == 4 :
        svaret = "interferens"
        svar = input ("""Når to eller flere bølger møtes og kombineres. Dette kan føre til konstruktiv interferens (der bølgene forsterker hverandre) eller destruktiv interferens (der bølgene kansellerer hverandre ut). Et eksempel på dette er bølger i vann som kan forsterke eller slokne hverandre. """)

    elif numb == 5 :
        svaret = "stående"
        svar = input ("""Bølger som ser ut til å stå stille, med punkter som ikke beveger seg (kalt knuter), og andre punkter som har maksimal bevegelse (kalt bueknoter). Dette skjer ofte i strenge eller i rør (som i musikkinstrumenter). """)

    elif numb == 6 :
        svaret = "resonans"
        svar = input("""Når et system vibrerer med maksimal amplitude på grunn av at frekvensen til en ytre bølge matcher systemets naturlige frekvens. Dette kan for eksempel være at en pendel svinger med større utslag når den utsettes for en ekstern kraft med riktig frekvens. """)

    elif numb == 7 :
        svaret = "langsbølger"
        svar = input("Lydbølger er et exempel på?: ")
    
    elif numb == 8 :
        svaret = "tversbølger"
        svar = input("vannbølger er et exempel på?:_________bølger ")

    elif numb == 9 :
        svaret = "mekaniske"
        svar = input("pisk er et exempel på?:________ bølger ")

    elif numb == 10 :
        svaret = "elektromagnetiske"
        svar = input("lys er et exempel på?:_______________bølger ")
    
    elif numb == 11 :
        svaret = "fiolett indigo blå grønn gul oransje rød"
        svar = input("soter fra kortest bølge lengde til lengst: Indigo Blå Rød Oransje Fiolett Gul Grønn ")

    elif numb == 12 :
        svaret = "2.4"
        svar = input("bluetooth frekvens er __GHz ")

    elif numb == 13 :
        svaret = "lorem ipsum"
        svar = input("soter fra lavest frekvens til høyset: ")

    elif numb == 14 :
        svaret = "lorem ipsum"
        svar = input("lorem ipsum")
    
    elif numb == 15 :
        svaret = "kvantemekaniske"
        svar = input("to svarte hull som koliderer lager?: ")




    elif numb == 700000:
        svaret = "doppler"
        svar = input("""En endring i frekvensen eller bølgelengden til en bølge i forhold til en observatør som beveger seg i forhold til bølgekilden. Dette fenomenet er kjent fra lyd, som når en bil som kjører forbi gir en høyere tone før den passerer og en lavere tone etterpå.""")

    