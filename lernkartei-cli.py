#!/usr/bin/env python3

import os
import sys

from lernkartei import Element, ElementStack, MAXLEVEL, strategy

# r"..." (raw string): Sonst würde Python die Backslashes im Logo als
# Steuerzeichen deuten und eine Warnung ausgeben.
TITLE = r"""
        __                    __              __       _
       / /   ___  _________  / /______ ______/ /____  (_)
      / /   / _ \/ ___/ __ \/ //_/ __ `/ ___/ __/ _ \/ /
     / /___/  __/ /  / / / / ,< / /_/ / /  / /_/  __/ /
    /_____/\___/_/  /_/ /_/_/|_|\__,_/_/   \__/\___/_/
    """


def clearscreen():
    # 'cls' unter Windows, 'clear' unter Linux und macOS
    os.system('cls' if os.name == 'nt' else 'clear')


def mainmenutitle():
    clearscreen()
    print(TITLE)


def formatdate(date):
    return date.strftime('%d.%m.%Y')


def toNumber(text):
    """Wandelt Text in eine Zahl um. Gibt None zurück, wenn das nicht geht."""
    try:
        return int(text)
    except ValueError:
        return None


def printElements(elements, showdate=False):
    for number, element in enumerate(elements, start=1):
        line = '{:d}) {:s} L{:d}'.format(number, element.name, element.level)
        if showdate:
            line += '  (fällig am {:s})'.format(formatdate(element.dateofnexttest))
        print(line)


def save(stack, filename):
    try:
        stack.saveToFile(filename)
    except OSError as err:
        print('Fehler beim Speichern: {}'.format(err))
        input('Weiter mit Enter\n>>> ')


def test(stack, filename, element):
    print('\nPrüfe: {:s} L{:d}'.format(element.name, element.level))
    antwort = input('Gewusst? (j/n)\n>>> ').strip().lower()
    if antwort == 'j':
        element.levelup()
        save(stack, filename)
    elif antwort == 'n':
        element.level0()
        save(stack, filename)
    else:
        input('Ungültige Eingabe. Weiter mit Enter\n>>> ')


def addElement(stack, filename):
    mainmenutitle()
    newelement = input('Neuer Eintrag (leer lassen zum Abbrechen):\n>>> ').strip()
    if newelement:
        stack.appendElement(Element(newelement))
        save(stack, filename)


def showAll(stack):
    mainmenutitle()
    print('### Alle Einträge ###')
    printElements(stack.elements, showdate=True)
    input('\nWeiter mit Enter\n>>> ')


def resetAll(stack, filename):
    mainmenutitle()
    print('### Wirklich alle Einträge zurücksetzen? ###')
    printElements(stack.elements)
    antwort = input('alle zurücksetzen? (j/n)\n>>> ').strip().lower()
    if antwort == 'j':
        for element in stack.elements:
            element.level0()
        save(stack, filename)
    else:
        input('### Keine Änderung ### Weiter mit Enter\n>>> ')


def removeElement(stack, filename):
    mainmenutitle()
    print('### Eintrag entfernen ###')
    printElements(stack.elements)
    number = toNumber(input('Entferne Eintrag Nummer... (leer lassen zum Abbrechen)\n>>> ').strip())

    if number is None:
        return
    if not 1 <= number <= len(stack.elements):
        input('Nicht in der Liste. Weiter mit Enter\n>>> ')
        return

    element = stack.elements[number - 1]
    antwort = input('{:s} L{:d} wirklich entfernen? (j/n)\n>>> '.format(element.name, element.level)).strip().lower()
    if antwort == 'j':
        stack.removeElement(element)
        save(stack, filename)


def mainmenu(stack, filename):
    """Zeigt das Hauptmenü einmal an. Gibt False zurück, wenn beendet werden soll."""
    mainmenutitle()
    print(stack.stackStats())
    print('(Level {:d} ist das höchste und wird alle {:d} Tage wiederholt.)\n'.format(MAXLEVEL, strategy[MAXLEVEL]))

    # Wichtig: Dieselbe Liste wird angezeigt UND für die Auswahl benutzt.
    # So passt die Nummer immer zum richtigen Eintrag.
    due = stack.findElementsToLearn()
    printElements(due)
    print(':p zeige alle :a hinzufügen :r entfernen :z alle zurücksetzen :q beenden')

    choice = input('\n>>> ').strip()

    if choice == ':q':
        return False
    elif choice == ':a':
        addElement(stack, filename)
    elif choice == ':p':
        showAll(stack)
    elif choice == ':z':
        resetAll(stack, filename)
    elif choice == ':r':
        removeElement(stack, filename)
    elif choice == '':
        pass  # nur Enter gedrückt: Menü neu anzeigen
    else:
        number = toNumber(choice)
        if number is None:
            input('Nicht erkannt. Weiter mit Enter\n>>> ')
        elif 1 <= number <= len(due):
            test(stack, filename, due[number - 1])
        else:
            input('Nicht in der Liste. Weiter mit Enter\n>>> ')

    return True


def main():
    if len(sys.argv) != 2:
        print('Aufruf: python3 lernkartei-cli.py <datei.txt>')
        sys.exit(1)

    filename = sys.argv[1]
    stack = ElementStack()

    try:
        existed = stack.loadFromFile(filename)
    except (OSError, ValueError) as err:
        print('Die Datei {!r} konnte nicht gelesen werden:'.format(filename))
        print(err)
        print('Das Programm wird beendet, damit die Datei nicht überschrieben wird.')
        sys.exit(1)

    if not existed:
        print('Die Datei {!r} gibt es noch nicht. Sie wird beim ersten Speichern angelegt.'.format(filename))
        input('Weiter mit Enter\n>>> ')

    try:
        while mainmenu(stack, filename):
            pass
    except (KeyboardInterrupt, EOFError):
        # Strg+C oder Strg+D: ohne Fehlermeldung beenden
        print()


if __name__ == '__main__':
    main()
