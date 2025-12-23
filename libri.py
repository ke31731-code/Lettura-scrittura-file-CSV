import csv

with open("libri.csv", "w", newline= "", encoding = "utf-8")as f:
    writer = csv.writer(f)
    writer.writerow(["titolo", "autore", "anno"])
    writer.writerow(["1984", "George Orwell", 1949])
    writer.writerow(["Il Grande Gatsby", "F.Scott Fitzgerald", 1925])
    writer.writerow(["Animal Farm", "George Orwell", 1945])


with open("libri.csv", "r", encoding= "utf-8") as f:
    reader = csv.reader(f)
    for riga in reader:
        print(riga)

class GestoreLibri:
    def __init__(self,file):
        self.file = file
    
    def leggi(self):
        with open(self.file, "r")as f:
            return list(csv.DictReader(f))
        
    def stampa(self):
        libri = self.leggi
        if not libri:
            print("Nessun libro trovato")
            return
        
    def stampa_autore(self,autore):
        libri = self.leggi()
        for libro in libri:
            if libro["autore"] == autore:
                print(f"Titolo: {libro['titolo']} Autore: {libro['autore']}")





g= GestoreLibri("libri.csv")
dati = g.leggi()
for libro in dati:
    print(libro["titolo"])

g.stampa_autore("George Orwell")
        
        

