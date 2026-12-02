from flask import Flask, jsonify
from models.auth_scraping import KontrolAutentikasi, KontrolScraping
from models.preprocessing import KontrolPreprocessing, KontrolPelabelan
from models.svm_engine import KontrolPembagianData, KontrolTraining, KontrolEvaluasi
from models.laporan import KontrolKlasifikasi, KontrolVisualisasi, KontrolLaporan

app = Flask(__name__)

auth = KontrolAutentikasi()
scraper = KontrolScraping()
prep = KontrolPreprocessing()
labeler = KontrolPelabelan()
splitter = KontrolPembagianData()
trainer = KontrolTraining()
evaluator = KontrolEvaluasi()
classifier = KontrolKlasifikasi()
visualizer = KontrolVisualisasi()
reporter = KontrolLaporan()

@app.route("/")
def home():
    return "Sistem Analisis Sentimen Ulasan Game Playstore (Algoritma SVM) Aktif!"

@app.route("/simulasi", methods=["GET"])
def simulasi_lengkap():
    # 1. Login
    status_login = auth.validasiData("admin@gmail.com", "12345")
    
    # 2. Dataset contoh untuk training & testing
    dataset = [
        ("Game ini sangat seru dan grafiknya mantap", 5),
        ("Gameplay keren banget bikin nagih", 5),
        ("Aplikasi bagus tidak pernah lag", 4),
        ("Sering force close dan lemot", 1),
        ("Jelek banget banyak bug setelah update", 2),
        ("Kecewa berat sinyalnya sering hilang", 1)
    ]
    
    # 3. Preprocessing & 4. Pelabelan
    X = [prep.jalankanPreprocessing(teks) for teks, _ in dataset]
    y = [labeler.prosesPelabelanSentimen(rating) for _, rating in dataset]
    
    # 5. Pembagian Data & 6. Training SVM
    X_train, X_test, y_train, y_test = splitter.bagidata(X, y, rasio_test=0.3)
    X_train_tfidf = trainer.transformasiTFIDF(X_train)
    trainer.prosesTrainingSVM(X_train_tfidf, y_train)
    
    # 7. Evaluasi Model
    hasil_eval = evaluator.jalankanEvaluasi(trainer.model, trainer.vectorizer, X_test, y_test)
    
    # 8. Klasifikasi Ulasan Baru
    uji_baru = classifier.klasifikasiUlasan("Game seru tapi kadang sedikit lag", prep, trainer)
    
    # 9. Visualisasi & 10. Laporan
    grafik = visualizer.buatGrafikSentimen([uji_baru])
    laporan = reporter.cetakLaporan([uji_baru], hasil_eval["f1_score"])
    
    return jsonify({
        "login": status_login,
        "evaluasi_f1_score": hasil_eval["f1_score"],
        "prediksi_ulasan_baru": uji_baru,
        "ringkasan_grafik": grafik,
        "laporan": laporan
    })

if __name__ == "__main__":
    app.run(debug=True)