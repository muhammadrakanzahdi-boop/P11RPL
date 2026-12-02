from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import classification_report, f1_score

class KontrolPembagianData:
    def bagidata(self, X, y, rasio_test=0.2):
        return train_test_split(X, y, test_size=rasio_test, random_state=42)

class KontrolTraining:
    def __init__(self):
        self.vectorizer = TfidfVectorizer()
        self.model = SVC(kernel='linear', probability=True)

    def transformasiTFIDF(self, X_train):
        return self.vectorizer.fit_transform(X_train)

    def prosesTrainingSVM(self, X_train_tfidf, y_train):
        self.model.fit(X_train_tfidf, y_train)
        return self.model

class KontrolEvaluasi:
    def jalankanEvaluasi(self, model, vectorizer, X_test, y_test):
        X_test_tfidf = vectorizer.transform(X_test)
        y_pred = model.predict(X_test_tfidf)
        skor_f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
        return {
            "f1_score": round(skor_f1, 2),
            "laporan": classification_report(y_test, y_pred, zero_division=0)
        }