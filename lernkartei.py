import datetime
import json
import os

# Abstand in Tagen bis zur nächsten Wiederholung, je Level.
# Das letzte Level ist das höchste. Karten auf dem höchsten Level werden
# trotzdem weiter wiederholt (alle strategy[-1] Tage), damit man sie nicht
# irgendwann doch vergisst.
strategy = [0, 1, 2, 4, 8, 16, 32]
MAXLEVEL = len(strategy) - 1

# Datumsformat in der Datei: Jahr-Monat-Tag, z. B. 2026-12-04.
# Unabhängig von Sprache und Land, und es sortiert sich richtig.
DATEFORMAT = '%Y-%m-%d'
# Format älterer Dateien. Wird nur noch gelesen, nie mehr geschrieben.
OLDDATEFORMAT = '%x'


def today():
    return datetime.date.today()


def parsedate(text):
    """
    Wandelt einen Text in ein Datum um.
    Versteht das neue Format (2026-12-04) und das alte (12/04/26).
    """
    for dateformat in (DATEFORMAT, OLDDATEFORMAT):
        try:
            return datetime.datetime.strptime(text, dateformat).date()
        except ValueError:
            pass
    raise ValueError('Unbekanntes Datumsformat: {!r}'.format(text))


class Element:
    def __init__(self, name, level=0, dateofcreation=None, dateofnexttest=None):
        self.name = name
        self.level = min(max(int(level), 0), MAXLEVEL)
        self.dateofcreation = dateofcreation or today()
        self.dateofnexttest = dateofnexttest or today()

    @classmethod
    def fromlist(cls, data):
        """Erzeugt ein Element aus einem Eintrag der Datei: [name, level, erstellt, fällig]"""
        name, level, strdateofcreation, strdateofnexttest = data
        return cls(str(name), level, parsedate(strdateofcreation), parsedate(strdateofnexttest))

    def levelup(self):
        """Gewusst: ein Level höher (höchstens MAXLEVEL) und nächsten Termin setzen."""
        self.level = min(self.level + 1, MAXLEVEL)
        self.dateofnexttest = today() + datetime.timedelta(days=strategy[self.level])

    def level0(self):
        """Nicht gewusst: zurück auf Level 0, sofort wieder fällig."""
        self.level = 0
        self.dateofnexttest = today()

    def isdue(self):
        return self.dateofnexttest <= today()

    def rename(self, newname):
        self.name = newname

    def setlevel(self, newlevel):
        self.level = min(max(int(newlevel), 0), MAXLEVEL)

    def setcreationdate(self, newdate):
        self.dateofcreation = parsedate(newdate)

    def setnextdate(self, newdate):
        self.dateofnexttest = parsedate(newdate)

    def dumps(self):
        return [
            self.name,
            self.level,
            self.dateofcreation.strftime(DATEFORMAT),
            self.dateofnexttest.strftime(DATEFORMAT),
        ]


class ElementStack:
    def __init__(self):
        """ Empty List """
        self.elements = []

    def loadFromFile(self, path):
        """
        Lädt die Kartei aus der Datei.
        Gibt False zurück, wenn die Datei noch nicht existiert (neue, leere Kartei).
        Ist die Datei kaputt, gibt es einen Fehler (ValueError oder OSError).
        Die Kartei bleibt dann absichtlich NICHT leer zurück, damit das Programm
        die Datei nicht aus Versehen mit einer leeren Liste überschreibt.
        """
        if not os.path.exists(path):
            self.elements = []
            return False

        with open(path, 'r', encoding='utf-8') as f:
            textelements = json.load(f)

        elements = []
        for number, entry in enumerate(textelements, start=1):
            try:
                elements.append(Element.fromlist(entry))
            except (ValueError, TypeError) as err:
                raise ValueError('Eintrag {:d} ist fehlerhaft: {!r} ({})'.format(number, entry, err))

        self.elements = elements
        return True

    def saveToFile(self, path):
        """
        Speichert die Kartei. Es wird zuerst in eine Hilfsdatei geschrieben und
        diese dann umbenannt. So bleibt die alte Datei heil, falls beim
        Schreiben etwas schiefgeht.
        """
        out = [element.dumps() for element in self.elements]
        tmppath = path + '.tmp'
        with open(tmppath, 'w', encoding='utf-8') as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        os.replace(tmppath, path)

    def appendElement(self, newElement):
        self.elements.append(newElement)

    def removeElement(self, element):
        self.elements.remove(element)

    def returnElementNames(self):
        return [element.name for element in self.elements]

    def findElementsToLearn(self):
        """
        Return list of Elements which need to be repeated.
        Gibt die Element-Objekte selbst zurück (nicht nur die Namen).
        Auch Karten auf dem höchsten Level kommen hier vor, wenn sie fällig sind.
        """
        return [element for element in self.elements if element.isdue()]

    def stackStats(self):
        """
        Return how many elements are in the respective levels.
        E.g.:
        L0:3 L1:1 L2:5 L3:0 L4:2 L5:0 L6:1
        2 Karten sind fällig.
        """
        levellist = [0] * len(strategy)
        for element in self.elements:
            levellist[element.level] += 1

        retstr = ' '.join('L{:d}:{:d}'.format(level, count) for level, count in enumerate(levellist))

        elementsdue = len(self.findElementsToLearn())
        if elementsdue == 1:
            retstr += '\n1 Karte ist fällig.'
        else:
            retstr += '\n{:d} Karten sind fällig.'.format(elementsdue)

        return retstr
