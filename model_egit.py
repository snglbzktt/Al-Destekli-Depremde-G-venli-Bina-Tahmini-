import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import joblib

# Veriyi Yükle
veri = pd.read_csv("bina_deprem_veriseti.csv")
X = veri[["bina_yasi", "kat_sayisi", "zemin_tipi", "beton_kalitesi"]]
y = veri["etiket"]

# Tren/Test Bölmesi
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Modeli Eğit (Random Forest)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Sonuçları Ölç (Raporun sonuç kısmı için çıktı verir)
tahminler = model.predict(X_test)
print(f"Model Başarı Oranı (Accuracy): %{accuracy_score(y_test, tahminler) * 100:.2f}")
print("Karmaşıklık Matrisi (Confusion Matrix):")
print(confusion_matrix(y_test, tahminler))

# Modeli pkl olarak kaydet
joblib.dump(model, "model.pkl")
print("-> 'model.pkl' dosyası başarıyla oluşturuldu!")