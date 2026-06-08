from flask import Flask, request, jsonify, render_template
import joblib
import sqlite3

app = Flask(__name__)

# SQLite Veritabanını Başlatma
def db_init():
    conn = sqlite3.connect("deprem_binalar.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tahminler (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bina_yasi INTEGER,
            kat_sayisi INTEGER,
            zemin_tipi INTEGER,
            beton_kalitesi INTEGER,
            sonuc TEXT
        )
    """)
    conn.commit()
    conn.close()

db_init()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/tahmin', methods=['POST'])
def tahmin_et():
    try:
        model = joblib.load("model.pkl")
        data = request.get_json()
        
        bina_yasi = int(data['bina_yasi'])
        kat_sayisi = int(data['kat_sayisi'])
        zemin_tipi = int(data['zemin_tipi'])
        beton_kalitesi = int(data['beton_kalitesi'])
        
        # Model tahmini (0 veya 1)
        tahmin = model.predict([[bina_yasi, kat_sayisi, zemin_tipi, beton_kalitesi]])[0]
        sonuc_metni = "GÜVENLİ" if tahmin == 1 else "RİSKLİ"
        
        # Veritabanına kaydetme işlemi
        conn = sqlite3.connect("deprem_binalar.db")
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO tahminler (bina_yasi, kat_sayisi, zemin_tipi, beton_kalitesi, sonuc) 
            VALUES (?, ?, ?, ?, ?)
        """, (bina_yasi, kat_sayisi, zemin_tipi, beton_kalitesi, sonuc_metni))
        conn.commit()
        conn.close()
        
        return jsonify({'sonuc': sonuc_metni})
    except Exception as e:
        return jsonify({'sonuc': 'Model henüz eğitilmedi veya bir hata oluştu.'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)