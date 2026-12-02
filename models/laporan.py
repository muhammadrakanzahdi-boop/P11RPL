class KontrolKlasifikasi:
    def klasifikasiUlasan(self, teks, preprocessor, trainer):
        teks_bersih = preprocessor.jalankanPreprocessing(teks)
        vektor = trainer.vectorizer.transform([teks_bersih])
        prediksi = trainer.model.predict(vektor)[0]
        return {"ulasan": teks, "sentimen": prediksi}

class KontrolVisualisasi:
    def buatGrafikSentimen(self, hasil_list):
        positif = sum(1 for h in hasil_list if h["sentimen"] == "Positif")
        negatif = sum(1 for h in hasil_list if h["sentimen"] == "Negatif")
        return {"Positif": positif, "Negatif": negatif}

class KontrolLaporan:
    def cetakLaporan(self, hasil_list, f1_score):
        return {
            "total_ulasan": len(hasil_list),
            "f1_score": f1_score,
            "detail": hasil_list
        }