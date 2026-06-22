# ChatBot NLP - Asisten Virtual Berbahasa Indonesia

## 📋 Deskripsi Proyek

Chatbot berbasis aturan (Rule-Based Chatbot) yang dibangun menggunakan Natural Language Processing (NLP) sederhana dengan Python. Chatbot ini dirancang untuk mensimulasikan percakapan dengan pengguna melalui teks dalam Bahasa Indonesia.

**Mata Kuliah:** Kecerdasan Buatan / Pemrosesan Bahasa Alami  
**Institusi:** Primakara University - Semester 6

---

## ✨ Fitur Utama

- **Pattern Matching**: Mendeteksi intent pengguna berdasarkan pola teks yang telah didefinisikan
- **Knowledge Base**: Database respons yang terstruktur untuk berbagai kategori percakapan
- **Preprocessing Teks**: Normalisasi input (huruf kecil, pembersihan karakter khusus)
- **Respons Acak**: Memberikan variasi respons untuk menghindari monotonitas
- **Riwayat Percakapan**: Menyimpan setiap pertukaran dialog selama sesi
- **Dukung Bahasa Indonesia**: Respons dan pattern matching dalam Bahasa Indonesia

---

## 🚀 Memulai

### Persyaratan
- Python 3.7 atau lebih tinggi
- Tidak ada library eksternal yang diperlukan (hanya menggunakan library standar Python)

### Instalasi
1. Klon atau unduh repository ini
2. Pastikan file `chatbot.py` tersedia di direktori Anda
3. Jalankan program dari terminal/command prompt

### Cara Menjalankan
```bash
python chatbot.py
```

---

## 💬 Cara Penggunaan

Setelah menjalankan program, chatbot akan menampilkan menu selamat datang. Ketik pertanyaan atau pernyataan Anda dan tekan Enter. Chatbot akan merespons berdasarkan intent yang terdeteksi.

### Contoh Percakapan
```
====================================================
   CHATBOT NLP - ASISTEN VIRTUAL BERBAHASA INDONESIA
====================================================
  Ketik 'exit' atau 'keluar' untuk mengakhiri sesi.
  Coba tanyakan: halo, NLP, AI, chatbot, jam berapa
====================================================

Anda    : halo
ChatBot : Halo! Selamat datang. Ada yang bisa saya bantu?

Anda    : apa kabar
ChatBot : Saya baik-baik saja, terima kasih sudah bertanya! Bagaimana dengan Anda?

Anda    : NLP itu apa
ChatBot : NLP (Natural Language Processing) adalah cabang kecerdasan buatan 
          yang memungkinkan komputer memahami dan memproses bahasa manusia.

Anda    : terima kasih
ChatBot : Sama-sama! Senang bisa membantu Anda.

Anda    : exit
ChatBot : Sampai jumpa! Semoga hari Anda menyenangkan.
```

---

## 🏗️ Struktur Proyek

```
chatbot.py
├── Database Pengetahuan (Knowledge Base)
│   └── responses: Koleksi respons untuk setiap intent
├── Pola Pencocokan (Pattern Matching)
│   └── patterns: Regex patterns untuk klasifikasi intent
└── Fungsi-Fungsi Utama
    ├── preprocess(): Normalisasi teks input
    ├── classify_intent(): Klasifikasi intent pengguna
    ├── get_response(): Ambil respons acak
    ├── chatbot_respond(): Fungsi utama chatbot
    └── main(): Program utama dengan loop interaktif
```

---

## 🔍 Cara Kerja

### 1. **Preprocessing**
Input pengguna diproses melalui beberapa tahap:
- Konversi ke huruf kecil (lowercase)
- Penghapusan tanda baca
- Penghapusan spasi berlebih

### 2. **Intent Classification**
Teks yang telah diproses dicocokkan dengan pola-pola yang telah didefinisikan menggunakan regex (regular expression) untuk menentukan intent pengguna.

### 3. **Response Generation**
Berdasarkan intent yang terdeteksi, chatbot memilih respons secara acak dari database yang tersedia.

### 4. **Output**
Respons ditampilkan kepada pengguna dan disimpan dalam riwayat percakapan.

---

## 📚 Kategori Intent yang Didukung

| Intent | Contoh Pola | Contoh Respons |
|--------|-------------|----------------|
| **Salam** | halo, hi, hello, selamat pagi | Halo! Selamat datang... |
| **Apa Kabar** | apa kabar, bagaimana kabar | Saya baik-baik saja... |
| **Nama** | siapa nama kamu, nama anda | Nama saya ChatBot-NLP... |
| **Waktu** | jam berapa, pukul berapa | Sekarang pukul... |
| **Tanggal** | tanggal berapa, hari ini | Hari ini adalah... |
| **NLP** | NLP, natural language processing | NLP adalah cabang AI... |
| **Chatbot** | chatbot, bot, asisten virtual | Chatbot adalah program... |
| **AI** | AI, artificial intelligence, ML | Kecerdasan Buatan adalah... |
| **Python** | python, bahasa python | Python adalah bahasa... |
| **Terima Kasih** | terima kasih, makasih, thanks | Sama-sama! Senang bisa membantu... |
| **Selamat Tinggal** | bye, sampai jumpa, exit | Sampai jumpa! Semoga hari Anda menyenangkan... |

---

## 🛠️ Komponen Teknis

### Library yang Digunakan
- `re`: Regular expression untuk pattern matching
- `random`: Pemilihan respons acak
- `datetime`: Pengambilan waktu dan tanggal saat ini

### Fungsi Kunci

#### `preprocess(text)`
Membersihkan dan menormalisasi input teks.

#### `classify_intent(text)`
Mencocokkan teks dengan pola-pola yang telah didefinisikan dan mengembalikan intent.

#### `get_response(intent)`
Mengembalikan respons acak berdasarkan intent yang diterima.

#### `chatbot_respond(user_input)`
Fungsi wrapper yang menggabungkan semua proses di atas.

#### `main()`
Loop utama program yang menangani interaksi pengguna secara berkelanjutan.

---

## 🎯 Keunggulan dan Keterbatasan

### ✅ Keunggulan
- Mudah dipahami dan dimodifikasi
- Tidak memerlukan training data
- Respons instan tanpa latensi
- Dapat dijalankan di sistem manapun dengan Python

### ⚠️ Keterbatasan
- Hanya menggunakan pattern matching sederhana (tidak menggunakan ML)
- Knowledge base terbatas pada topik yang telah didefinisikan
- Tidak dapat memahami konteks percakapan yang kompleks
- Tidak ada pembelajaran dari interaksi sebelumnya

---

## 📈 Pengembangan Lebih Lanjut

Untuk meningkatkan chatbot, Anda dapat:
1. **Tambah Knowledge Base**: Menambahkan lebih banyak intent dan respons
2. **Machine Learning**: Menggunakan library seperti NLTK, spaCy, atau transformers
3. **Database Integration**: Menyimpan riwayat percakapan ke database
4. **Web Interface**: Membuat antarmuka web menggunakan Flask atau Django
5. **NLU Advance**: Implementasi Named Entity Recognition (NER) dan sentiment analysis
6. **Memory Management**: Menambahkan konteks percakapan multi-turn

---

## 📝 Catatan

- Respons yang ditampilkan dipilih secara acak dari opsi yang tersedia untuk memberikan variasi
- Program akan menghitung total pesan saat sesi berakhir
- Tekan `Ctrl+C` untuk menghentikan program secara paksa jika diperlukan

---

## 👨‍💼 Informasi Penulis

**Proyek:** UAS Mata Kuliah Kecerdasan Buatan / NLP  
**Universitas:** Primakara University  
**Semester:** 6  
**Tahun:** 2026  

---

## 📄 Lisensi

Proyek ini dibuat untuk keperluan akademis.

---

## 🤝 Kontribusi

Silakan modifikasi dan kembangkan chatbot ini sesuai kebutuhan Anda!

---

**Selamat menggunakan ChatBot NLP! 🤖**
