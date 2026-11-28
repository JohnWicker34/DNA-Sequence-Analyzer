class DNASequence:

    countBases = {"A": 0, "C": 0, "G": 0, "T": 0}
    seqs = []
    ids  = []
    old_ids = set()
    DNA_SEQUENCES = {}

    with open("data.csv", "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            stuff = line.split(",")
            if len(stuff) < 2:
                continue
            seq_id = stuff[0]
            seq_val = stuff[1]

            if seq_id and seq_val:
                ids.append(seq_id)
                seqs.append(seq_val)
                DNA_SEQUENCES[seq_id] = seq_val
                old_ids.add(seq_id)


    def __init__(self):
        self.__seq = "" 
        self.__id = ""

    def __str__(self):
        return f"seq: {self.__seq}, id: {self.__id})"

    def getId(self):
        return self.__id

    def setId(self, id):
        self._settingID(id)

    def _settingID(self, id):
        while id in DNASequence.ids:
            id = input("ID already exists, enter a different ID: ")
        DNASequence.ids.append(id)
        self.__id = id


    def getSeq(self):
        return self.__seq

    def setSeq(self, seq):
        DNASequence.__settingSeq(self, seq)

    #dont change ever
    def __settingSeq(self, seq):
        DNASequence.seqs.append(seq)
        self.__seq = seq
        self.countBase()
        DNASequence.constructDict(self)

    def constructDict(self):
        for i in range(len(DNASequence.seqs)):
            DNASequence.DNA_SEQUENCES[DNASequence.ids[i]] = DNASequence.seqs[i]

    def countBase(self):
        DNASequence.countBases["A"] = self.__seq.count("A")
        DNASequence.countBases["C"] = self.__seq.count("C")
        DNASequence.countBases["G"] = self.__seq.count("G")
        DNASequence.countBases["T"] = self.__seq.count("T")

def makeNewDNA():
    dna = DNASequence()
    id = input("Enter your ID: ")
    DNASequence.setId(dna, id)
    seq = input("Enter your DNA sequence: ")
    DNASequence.setSeq(dna, seq)

    return dna


def getGCpercentage(id):
    while id not in DNASequence.DNA_SEQUENCES:
        id = input("ID not found re-enter id: ")
    if len(id) == 0:
        raise ValueError("The length of the id can't be 0")
    GC = DNASequence.countBases["G"] + DNASequence.countBases["C"]
    return 100 * (GC / len(DNASequence.DNA_SEQUENCES[id]))


def reverseComplement(id):
    while id not in DNASequence.DNA_SEQUENCES:
        id = input("ID not found re-enter id: ")
    complement = ""

    for char in DNASequence.DNA_SEQUENCES[id]:
        match char:
            case 'A':
                complement += "T"
            case 'T':
                complement += "A"
            case 'G':
                complement += "C"
            case 'C':
                complement += "G"
            case _:
                ...
    return complement[::-1]


def promptChoice(prompt, err):
    while True:
        try:
            choice = int(input((prompt)))
        except ValueError:
            print(err)
        else:
            return choice

def findId(sequence):
    all_ids = []
    for id, seq in DNASequence.DNA_SEQUENCES.items():
        if sequence == seq:
            all_ids.append(id)
    return all_ids

def findSeq(id):
    while id not in DNASequence.DNA_SEQUENCES:
        id = input("ID not found re-enter id: ")

    return DNASequence.DNA_SEQUENCES[id] 

def findPattern(id, pattern):
    while id not in DNASequence.DNA_SEQUENCES:
        id = input("ID not found re-enter id: ")

    sequence = DNASequence.DNA_SEQUENCES[id].upper()
    pattern = pattern.upper()

    positions = []
    for i in range(len(sequence) - len(pattern) + 1):
        if sequence[i:i + len(pattern)] == pattern:
            positions.append(i)

    return positions

