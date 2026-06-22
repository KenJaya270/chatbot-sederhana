"""
=============================================================
  CHATBOT BERBASIS ATURAN (RULE-BASED CHATBOT)
  Menggunakan NLP Sederhana dengan Python
  Mata Kuliah : Kecerdasan Buatan / Pemrosesan Bahasa Alami
=============================================================
"""

import re
import random
import datetime

# =============================================
# DATABASE PENGETAHUAN CHATBOT (Knowledge Base)
# =============================================

responses = {
    # Sapaan
    "salam": [
        "Halo! Selamat datang. Ada yang bisa saya bantu?",
        "Hai! Saya siap membantu Anda hari ini.",
        "Selamat datang! Apa yang ingin Anda tanyakan?"
    ],
    "apa_kabar": [
        "Saya baik-baik saja, terima kasih sudah bertanya! Bagaimana dengan Anda?",
        "Alhamdulillah baik! Ada yang bisa saya bantu?"
    ],
    "nama": [
        "Nama saya adalah ChatBot-NLP, asisten virtual yang siap membantu Anda!",
        "Saya dipanggil ChatBot. Senang berkenalan dengan Anda!"
    ],
    # Pertanyaan umum
    "waktu": [
        f"Sekarang pukul {datetime.datetime.now().strftime('%H:%M:%S')} WIB."
    ],
    "tanggal": [
        f"Hari ini adalah {datetime.datetime.now().strftime('%A, %d %B %Y')}."
    ],
    # Topik akademik
    "nlp": [
        "NLP (Natural Language Processing) adalah cabang kecerdasan buatan yang memungkinkan komputer memahami dan memproses bahasa manusia.",
        "Natural Language Processing adalah teknologi yang membuat komputer bisa 'mengerti' bahasa manusia secara alami."
    ],
    "chatbot": [
        "Chatbot adalah program komputer yang dirancang untuk mensimulasikan percakapan dengan manusia menggunakan teks atau suara.",
        "Saya adalah contoh chatbot! Chatbot bekerja dengan mencocokkan pola input pengguna dan memberikan respons yang sesuai."
    ],
    "ai": [
        "Kecerdasan Buatan (Artificial Intelligence) adalah simulasi kecerdasan manusia yang diprogram ke dalam mesin.",
        "AI mencakup berbagai teknologi seperti Machine Learning, Deep Learning, NLP, dan Computer Vision."
    ],
    "python": [
        "Python adalah bahasa pemrograman tingkat tinggi yang populer untuk pengembangan AI dan NLP karena sintaksnya yang mudah dipahami.",
        "Python memiliki banyak library untuk NLP seperti NLTK, spaCy, dan transformers."
    ],
    # Perpisahan
    "selamat_tinggal": [
        "Sampai jumpa! Semoga hari Anda menyenangkan.",
        "Terima kasih telah menggunakan layanan saya. Sampai jumpa!",
        "Selamat tinggal! Jangan ragu untuk kembali jika butuh bantuan."
    ],
    # Ucapan terima kasih
    "terima_kasih": [
        "Sama-sama! Senang bisa membantu Anda.",
        "Dengan senang hati! Ada lagi yang ingin Anda tanyakan?",
        "Terima kasih kembali! Saya selalu siap membantu."
    ],
    # Default
    "tidak_dikenal": [
        "Maaf, saya kurang memahami pertanyaan Anda. Bisakah Anda ulangi dengan cara lain?",
        "Hmm, saya belum bisa menjawab itu. Coba tanyakan hal lain!",
        "Pertanyaan yang menarik! Sayangnya pengetahuan saya terbatas. Coba tanyakan tentang NLP, AI, Python, atau hal umum lainnya."
    ]
}

# =============================================
# POLA PENCOCOKAN (Pattern Matching)
# =============================================

patterns = {
    "salam": [
        r"\b(halo|hai|hello|hi|selamat pagi|selamat siang|selamat malam|selamat sore|assalamualaikum)\b"
    ],
    "apa_kabar": [
        r"\b(apa kabar|bagaimana kabar|gimana kabar|how are you)\b"
    ],
    "nama": [
        r"\b(siapa nama(mu|kamu)?|nama kamu|nama anda|kamu siapa|anda siapa|who are you)\b"
    ],
    "waktu": [
        r"\b(jam berapa|pukul berapa|waktu sekarang|what time)\b"
    ],
    "tanggal": [
        r"\b(hari apa|tanggal berapa|hari ini|today|sekarang tanggal)\b"
    ],
    "nlp": [
        r"\b(nlp|natural language processing|pemrosesan bahasa alami|bahasa alami)\b"
    ],
    "chatbot": [
        r"\b(chatbot|chat bot|bot|robot chat|asisten virtual)\b"
    ],
    "ai": [
        r"\b(ai|artificial intelligence|kecerdasan buatan|machine learning|deep learning)\b"
    ],
    "python": [
        r"\b(python|bahasa python|pemrograman python)\b"
    ],
    "selamat_tinggal": [
        r"\b(bye|goodbye|sampai jumpa|selamat tinggal|dadah|pamit|exit|quit|keluar)\b"
    ],
    "terima_kasih": [
        r"\b(terima kasih|makasih|thanks|thank you|thx|tq)\b"
    ]
}

# =============================================
# FUNGSI-FUNGSI UTAMA CHATBOT
# =============================================

def preprocess(text):
    """
    Preprocessing teks: ubah ke huruf kecil dan bersihkan karakter khusus
    """
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)  # Hapus tanda baca
    text = re.sub(r"\s+", " ", text).strip()  # Hapus spasi berlebih
    return text

def classify_intent(text):
    """
    Klasifikasi intent pengguna berdasarkan pattern matching
    """
    text = preprocess(text)
    for intent, pattern_list in patterns.items():
        for pattern in pattern_list:
            if re.search(pattern, text):
                return intent
    return "tidak_dikenal"

def get_response(intent):
    """
    Ambil respons acak berdasarkan intent yang terdeteksi
    """
    return random.choice(responses.get(intent, responses["tidak_dikenal"]))

def chatbot_respond(user_input):
    """
    Fungsi utama: terima input, proses, dan kembalikan respons
    """
    if not user_input.strip():
        return "Silakan ketik sesuatu untuk memulai percakapan."

    intent = classify_intent(user_input)
    response = get_response(intent)
    return response

# =============================================
# PROGRAM UTAMA (MAIN LOOP)
# =============================================

def main():
    print("=" * 55)
    print("   CHATBOT NLP - ASISTEN VIRTUAL BERBAHASA INDONESIA")
    print("=" * 55)
    print("  Ketik 'exit' atau 'keluar' untuk mengakhiri sesi.")
    print("  Coba tanyakan: halo, NLP, AI, chatbot, jam berapa")
    print("=" * 55)
    print()

    # Riwayat percakapan
    history = []

    while True:
        try:
            user_input = input("Anda    : ").strip()

            if not user_input:
                continue

            # Cek perintah keluar
            intent = classify_intent(user_input)
            response = get_response(intent)

            # Simpan ke riwayat
            history.append({"user": user_input, "bot": response})

            print(f"ChatBot : {response}")
            print()

            # Keluar jika intent selamat_tinggal
            if intent == "selamat_tinggal":
                print("=" * 55)
                print(f"  Sesi berakhir. Total pesan: {len(history)}")
                print("=" * 55)
                break

        except KeyboardInterrupt:
            print("\n\nSesi dihentikan. Sampai jumpa!")
            break

if __name__ == "__main__":
    main()
