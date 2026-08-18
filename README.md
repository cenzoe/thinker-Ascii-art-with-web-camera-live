# 🎥 ASCII-Art Veb-Kamera Filtri

Veb-kameradan real vaqtda video oqimini olib, har bir freymni ASCII
belgilariga aylantiradigan va tkinter oynasida "matrix" uslubida
ko'rsatadigan Python dasturi.

![Rejim](https://img.shields.io/badge/Python-3.8+-blue) ![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20macOS-lightgrey)

---

## ✨ Imkoniyatlar

- 📷 Real vaqtda veb-kamera video oqimi (OpenCV)
- 🔤 Har bir kadr ASCII belgilariga (` .:-=+*#%@`) aylantiriladi
- 🎨 Ikki rang rejimi: **matrix** (yashil) va **mono** (oq-qora)
- 🎚 Zichlik (detail darajasi) slider orqali sozlanadi
- ⚡ FPS real vaqtda ekranda ko'rsatiladi
- 📸 Joriy kadrni `.txt` yoki `.png` formatda saqlash
- ⏸ Pauza / davom ettirish tugmasi
- 🖥 To'liq oynani egallaydigan, qora fon dizayni

---

## 📦 Talablar

- Python 3.8 yoki undan yuqori
- Veb-kamera (ichki yoki tashqi)

Kerakli kutubxonalar:
- `opencv-python`
- `numpy`
- `pillow`

---

## ⚙️ O'rnatish

### 1. Loyihani yuklab oling

`main.py` faylini o'zingizga qulay papkaga joylashtiring, masalan:

```bash
mkdir ascii-webcam
cd ascii-webcam
# main.py faylini shu papkaga ko'chiring
```

### 2. Virtual environment yarating (tavsiya etiladi)

Ayniqsa Arch Linux, Debian 12+ kabi "externally managed" tizimlarda
bu majburiy bosqich:

```bash
python -m venv venv
```

Faollashtiring:

**Linux / macOS:**
```bash
source venv/bin/activate
```

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

### 3. Kutubxonalarni o'rnating

```bash
pip install --upgrade pip
pip install opencv-python numpy pillow
```

> ⚠️ Agar `error: externally-managed-environment` xatosi chiqsa —
> venv faollashtirilmagan degani. 2-bosqichga qayting.

---

## ▶️ Ishga tushirish

```bash
python main.py
```

Dastur ochilganda kamera avtomatik ishga tushadi va ASCII tasvir
real vaqtda yangilanib turadi.

---

## 🖱 Interfeys bilan ishlash

| Element | Vazifasi |
|---|---|
| **FPS** | Joriy kadrlar tezligini ko'rsatadi |
| **Zichlik slideri** | ASCII ustunlar sonini (40–200) o'zgartiradi — qanchalik yuqori bo'lsa, tasvir shunchalik batafsil bo'ladi |
| **Rang rejimi** | `matrix` (yashil) yoki `mono` (oq-qora) rejimini tanlaydi |
| **⏸ Pauza** | Video oqimini to'xtatadi / davom ettiradi |
| **📸 Screenshot (.txt)** | Joriy ASCII kadrni matn faylga saqlaydi |
| **🖼 Screenshot (.png)** | Joriy ASCII kadrni rasm faylga saqlaydi |

---

## 🗂 Loyiha tuzilishi

```
ascii-webcam/
├── main.py       # Asosiy dastur
├── README.md     # Ushbu fayl
└── venv/         # Virtual environment (o'zingiz yaratasiz)
```

---

## 🛠 Muammolarni bartaraf etish

**`ModuleNotFoundError: No module named 'cv2'`**
→ Kutubxonalar o'rnatilmagan yoki venv faollashtirilmagan. "O'rnatish"
bo'limidagi 2–3 bosqichlarni qayta bajaring.

**`error: externally-managed-environment`**
→ Tizim Python'i himoyalangan (PEP 668). Venv ishlatish shart —
pacman/apt orqali to'g'ridan-to'g'ri pip ishlatib bo'lmaydi.

**Kamera ochilmayapti / qora ekran**
→ Boshqa dastur (Zoom, brauzer va h.k.) kamerani band qilmaganini
tekshiring. Bir nechta kamera bo'lsa, `main.py` ichida
`cv2.VideoCapture(0)` qatoridagi `0` raqamini `1` ga o'zgartirib ko'ring.

**PNG screenshotda shrift xato ko'rinishi**
→ `cour.ttf` shrifti topilmasa, dastur avtomatik standart shriftga
o'tadi — bu xato emas, faqat vizual sifat biroz pasayadi.

---

## 📄 Litsenziya

Ushbu loyiha shaxsiy va o'quv maqsadlarida erkin foydalanish uchun
ochiq. Xohlagancha o'zgartiring va rivojlantiring.
