# Sofra Restoran Web Sitesi

Flask ile yazılmış tam restoran web sitesi.

## Kurulum

```bash
# 1. Sanal ortam oluşturun (isteğe bağlı ama önerilir)
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows

# 2. Gereksinimleri yükleyin
pip install -r requirements.txt

# 3. Uygulamayı çalıştırın
python app.py
```

Tarayıcınızda http://localhost:5000 adresine gidin.

## Sayfalar

- `/`             → Ana sayfa (hero, öne çıkan yemekler)
- `/menu`         → Tam menü (kategoriye göre filtreleme)
- `/rezervasyon`  → Rezervasyon formu

## API Endpointleri

- `GET  /api/menu`         → JSON formatında menü
- `POST /api/rezervasyon`  → Rezervasyon oluşturma

## Yapı

```
restaurant/
├── app.py               # Flask uygulaması
├── requirements.txt
├── templates/
│   ├── base.html        # Ortak şablon (nav, footer)
│   ├── index.html       # Ana sayfa
│   ├── menu.html        # Menü sayfası
│   └── rezervasyon.html # Rezervasyon sayfası
└── static/
    └── css/
        └── style.css    # Tüm stiller
```
