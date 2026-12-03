import datetime
import json

strategy = [0, 1, 2, 4, 8, 16, 32]

class Element:
    def __init__(self, name, level, strdateofcreation, strdateofnexttest):
        self.name = name
        self.level = level
        self.dateofcreation = datetime.datetime.strptime(strdateofcreation, '%x')
        self.dateofnexttest = datetime.datetime.strptime(strdateofnexttest, '%x')

    def levelup(self):
        if self.level < len(strategy):
            self.level = self.level + 1
            self.dateofnexttest = datetime.datetime.now() + datetime.timedelta(days = strategy[self.level] )
        else:
            self.level = len(strategy)
            self.dateofnexttest = datetime.datetime.now() + datetime.timedelta(days = strategy[len(strategy) - 1] )

    def level0(self):
        self.level = 0
        self.dateofnexttest = datetime.datetime.now()

    def rename(self, newname):
        self.name = newname

    def setlevel(self, newlevel):
        self.level = newlevel

    def setcreationdate(self, newdate):
        self.dateofcreation = datetime.datetime.strptime(newdate, '%x')

    def setnextdate(self, newdate):
        self.dateofnexttest = datetime.datetime.strptime(newdate, '%x')

    def dumps(self):
        return [
        self.name, 
        self.level, 
        self.dateofcreation.strftime('%x'), 
        self.dateofnexttest.strftime('%x')
        ]

class ElementStack:
    def __init__(self):
        """ Empty List """
        self.elements = []

    def loadFromFile(self, path):
        try:
            f = open(path, 'r')
            textelements = json.load(f)
            f.close()

            self.elements = []

            for i in textelements:
                self.elements.append( 
                Element(i[0], i[1], i[2], i[3])
                )    
            return 0
        except Exception as err:
            print(err)
            return 1

    def saveToFile(self, path):
        try:
            out = []
            for i in self.elements:
                out.append(i.dumps())
    
            f = open(path, 'w')
            json.dump(out, f)
    
            f.close()
        except Exception as err:
            print(err)

    def appendElement(self, newElement):
        self.elements.append(newElement)

#    def removeElement(self, elementname):
#        for i in self.elements:
#            if i.name == elementname: 
#                self.elements.remove(i)

    def returnElementNames(self):
        retlist = []
        for i in self.elements:
            retlist.append(i.name)

        return retlist

    def findElementsToLearn(self):
        """
        Return list of Elements which need to be repeated.
        """
        learnlist = []
        for i in self.elements:
            if i.dateofnexttest <= datetime.datetime.now():
                learnlist.append(i.name)

        return learnlist

    def findElementIndex(self, elementname):
        """
        Return Index in Stack
        """
        for i in range(0,len(self.elements)):
            if self.elements[i].name == elementname:
                return i

        return -1


    def askElement(self, elementname):
        """
        Repeat specific Element.
        """
        # not implemented
        pass

    def askRandElement(self):
        """
        Ask a Random Element of elements which need to be repeated.
        """
        # not implemented
        pass

    def stackStats(self):
        """
        Return how many elements are in the respective levels.
        E.g.:
        L0:3 L1:1 L2:5 L4:2
        2 element(s) are due.
        """
        levellist = []
        elementsdue =0 
        retstr = ''

        for i in range(0,len(strategy)):
            levellist.append(0)

        for j in self.elements:
            levellist[j.level] += 1
# Nur zählen, wenn kleiner max Level
            if j.dateofnexttest <= datetime.datetime.now():
                if j.level < len(strategy)-1:
                    elementsdue += 1

        for k in range(0, len(levellist)):
            retstr += 'L{:d}:{:d} '.format(k, levellist[k])

        if elementsdue == 1:
            retstr += '\n{:d} element is due.'.format(elementsdue)
        else:
            retstr += '\n{:d} elements are due.'.format(elementsdue)

        return retstr
        
