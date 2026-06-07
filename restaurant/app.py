from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

menu = {
    "baslangiclar": [
        {"id": 1, "ad": "Mercimek Çorbası", "fiyat": 85, "aciklama": "Geleneksel Türk mercimek çorbası, limon ve nane ile", "emoji": "🍲"},
        {"id": 2, "ad": "Sigara Böreği", "fiyat": 95, "aciklama": "Çıtır yufka içinde beyaz peynir ve maydanoz", "emoji": "🥐"},
        {"id": 3, "ad": "Humus", "fiyat": 110, "aciklama": "Ev yapımı humus, zeytinyağı ve sumak ile", "emoji": "🫙"},
        {"id": 4, "ad": "Cacık", "fiyat": 75, "aciklama": "Yoğurt, salatalık, sarımsak ve dereotu", "emoji": "🥗"},
    ],
    "ana_yemekler": [
        {"id": 5, "ad": "Kuzu Şiş", "fiyat": 380, "aciklama": "Izgarada pişirilmiş marineli kuzu eti, pilav ve mezelerle", "emoji": "🍢"},
        {"id": 6, "ad": "Adana Kebap", "fiyat": 340, "aciklama": "Acılı kıyma kebabı, lavaş ve közlenmiş biber", "emoji": "🌮"},
        {"id": 7, "ad": "Levrek Izgara", "fiyat": 420, "aciklama": "Taze deniz levreği, zeytinyağlı sebzeler ile", "emoji": "🐟"},
        {"id": 8, "ad": "Mantı", "fiyat": 195, "aciklama": "El yapımı mantı, yoğurt ve domates sosu ile", "emoji": "🥟"},
        {"id": 9, "ad": "İmam Bayıldı", "fiyat": 175, "aciklama": "Fırında patlıcan, domates ve soğanla", "emoji": "🍆"},
    ],
    "tatlilar": [
        {"id": 10, "ad": "Baklava", "fiyat": 145, "aciklama": "Antep fıstıklı ev yapımı baklava", "emoji": "🍮"},
        {"id": 11, "ad": "Sütlaç", "fiyat": 95, "aciklama": "Fırında sütlaç, tarçın ve dut pekmezi ile", "emoji": "🍚"},
        {"id": 12, "ad": "Künefe", "fiyat": 165, "aciklama": "Sıcak kadayıf, peynir ve şerbet ile", "emoji": "🧀"},
    ],
    "icecekler": [
        {"id": 13, "ad": "Çay", "fiyat": 25, "aciklama": "Türk çayı, demlik ile", "emoji": "🍵"},
        {"id": 14, "ad": "Türk Kahvesi", "fiyat": 55, "aciklama": "Geleneksel köpüklü Türk kahvesi", "emoji": "☕"},
        {"id": 15, "ad": "Ayran", "fiyat": 35, "aciklama": "Ev yapımı soğuk ayran", "emoji": "🥛"},
        {"id": 16, "ad": "Şalgam", "fiyat": 40, "aciklama": "Ekşi Adana şalgamı", "emoji": "🧃"},
    ],
}

rezervasyonlar = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/menu")
def menu_page():
    return render_template("menu.html", menu=menu)

@app.route("/rezervasyon")
def rezervasyon_page():
    return render_template("rezervasyon.html")

@app.route("/api/rezervasyon", methods=["POST"])
def rezervasyon_yap():
    data = request.json
    rezervasyon = {
        "id": len(rezervasyonlar) + 1,
        "ad_soyad": data.get("ad_soyad"),
        "telefon": data.get("telefon"),
        "tarih": data.get("tarih"),
        "saat": data.get("saat"),
        "kisi_sayisi": data.get("kisi_sayisi"),
        "notlar": data.get("notlar", ""),
        "olusturulma": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    rezervasyonlar.append(rezervasyon)
    return jsonify({"basarili": True, "mesaj": f"Rezervasyonunuz alındı! Rezervasyon No: #{rezervasyon['id']}", "id": rezervasyon["id"]})

@app.route("/api/menu")
def api_menu():
    return jsonify(menu)

if __name__ == "__main__":
    app.run(debug=True)
