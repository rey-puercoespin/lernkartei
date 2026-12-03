#!/usr/bin/env python3

from lernkartei import *
import sys
import os

mystack = ElementStack()

try:
    filename = sys.argv[1]
    mystack.loadFromFile(filename)
except Exception as err:
    quit(err)

def mainmenutitle():
    os.system('clear')
    print("""
        __                    __              __       _ 
       / /   ___  _________  / /______ ______/ /____  (_)
      / /   / _ \/ ___/ __ \/ //_/ __ `/ ___/ __/ _ \/ / 
     / /___/  __/ /  / / / / ,< / /_/ / /  / /_/  __/ /  
    /_____/\___/_/  /_/ /_/_/|_|\__,_/_/   \__/\___/_/   
    """)

def mainmenu():
    global filename
    global mystack

    try:
        mystack.loadFromFile(filename)
    except Exception as err:
        quit(err)


    print(mystack.stackStats())
    
    i = 0
    for k in mystack.findElementsToLearn():
        i += 1
# Level6 ausblenden (notwendig, weil es sonst an anderen Stellen index out of range Fehler gibt. Größerer Aufwand das zu beheben
        if ( mystack.elements[mystack.findElementIndex(k)].level < 6):
            print("{:d}) {:s} L{:d}".format(i, k,mystack.elements[mystack.findElementIndex(k)].level))
    print(":p zeige alle :a hinzufügen :r entfernen :z alle zurücksetzen :q beenden")

    myelementname = input("\n>>> ")

    if myelementname ==":q":
        quit()
    elif myelementname ==":a":
        mainmenutitle()
        newelement = input("Neuer Eintrag:\n>>> ")
        jetzt = datetime.datetime.now().strftime('%x')
        mystack.appendElement(Element(newelement, 0, jetzt, jetzt))
        mystack.saveToFile(filename)

    elif myelementname ==":p":
        mainmenutitle()
        print("### Alle Einträge ###")
        i = 0
        for k in mystack.returnElementNames():
            i += 1
            print("{:d}) {:s} L{:d}".format(i, k, mystack.elements[mystack.findElementIndex(k)].level))
        input("Press Enter:\n>>> ")

    elif myelementname ==":z":
        mainmenutitle()
        print("### Wirklich alle Einträge zurücksetzen? ###")
        i = 0
        for k in mystack.returnElementNames():
            i += 1
            print("{:d}) {:s} L{:d}".format(i, k, mystack.elements[mystack.findElementIndex(k)].level))
        antwort = input("alle zurücksetzen? (j/n)\n>>> ")
        if antwort == 'j':
            for k in mystack.returnElementNames():
                mystack.elements[mystack.findElementIndex(k)].level0()
            mystack.saveToFile(filename)
        elif antwort == 'n':
            print("### Keine Änderung ###")

    elif myelementname ==":r":
        allElements = mystack.returnElementNames()
        i = 0
        for k in allElements:
            i += 1
            print("{:d}) {:s} L{:d}".format(i, k,mystack.elements[i-1].level))

        myelementnumber = int(input("Entferne Eintrang Nummer...\n>>> "))

        if ( myelementnumber > 0 and myelementnumber <= len(mystack.elements)):
            input("Entferne {:s} L{:d} aus Kartei.".format(mystack.elements[myelementnumber-1].name, 
            mystack.elements[myelementnumber-1].level))

            mystack.elements.remove( mystack.elements[myelementnumber-1] )
            mystack.saveToFile(filename)
        else:
            input("Nicht in der Liste.")

###############
# Bug
# mystack.elements[i] -> i entspricht nicht der Zeilenauswahl, weil nur die fälligen aufgelistet werden. --> Muss überall korrigiert werden

    else:
        try:
            myelementnumber = int(myelementname)
            if ( myelementnumber > 0 and myelementnumber <= len(mystack.elements)):
                nametotest = mystack.findElementsToLearn()[myelementnumber - 1]
                print("Prüfe: {:s} L{:d}".format(mystack.elements[mystack.findElementIndex(nametotest)].name, 
                mystack.elements[mystack.findElementIndex(nametotest)].level))

                antwort = input("Gewusst? (j/n)\n>>> ")
                if antwort == 'j':
                    mystack.elements[mystack.findElementIndex(nametotest)].levelup()
                    mystack.saveToFile(filename)
                elif antwort == 'n':
                    mystack.elements[mystack.findElementIndex(nametotest)].level0()
                    mystack.saveToFile(filename)
                else:
                    input("Ungültige Eingabe.")
            else:
                input("Nicht in der Liste.")
        except Exception as err:
            print(err)
            input("Nicht erkannt.")


while True:
    mainmenutitle()
    mainmenu()
