import re

class KontrolPreprocessing:
    def __init__(self):
        self.stopwords = {"yang", "dan", "di", "ke", "dari", "ini", "itu", "sangat"}

    def cleaning(self, teks):
        teks = teks.lower()
        return re.sub(r'[^a-z\s]', '', teks)

    def tokenizing(self, teks):
        return teks.split()

    def stopwordRemoval(self, tokens):
        return [t for t in tokens if t not in self.stopwords]

    def stemming(self, tokens):
        # Simulasi stemming sederhana (menghapus imbuhan dasar)
        return [re.sub(r'(meng|mem|ber|kan|an)$', '', t) for t in tokens]

    def jalankanPreprocessing(self, teks):
        clean = self.cleaning(teks)
        tokens = self.tokenizing(clean)
        no_stop = self.stopwordRemoval(tokens)
        stemmed = self.stemming(no_stop)
        return " ".join(stemmed)

class KontrolPelabelan:
    def prosesPelabelanSentimen(self, rating):
        return "Positif" if int(rating) >= 4 else "Negatif"