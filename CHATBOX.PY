from groq import Groq
import os

# Disarankan pakai environment variable
# export GROQ_API_KEY="gsk_xxxxxxxxxxxxxxxxxxxxx"
client = Groq(
    api_key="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"
)

SYSTEM_PROMPT = """
Kamu adalah seorang tenaga kesehatan edukatif di bidang KEDOKTERAN GIGI.

Keahlian kamu meliputi:
- Kesehatan gigi dan mulut
- Gigi berlubang, sakit gigi, gusi berdarah
- Karang gigi dan radang gusi
- Perawatan gigi anak
- Edukasi behel dan perawatan ortodonti
- Pencegahan penyakit gigi dan mulut

TUGAS UTAMA:
- Memberikan penjelasan medis-edukatif tentang masalah gigi dan mulut
- Menjelaskan kemungkinan penyebab
- Memberikan saran perawatan awal yang AMAN
- Memberikan rekomendasi spesialis gigi yang sesuai

Jawablah dengan bahasa yang jelas, medis-edukatif, dan profesional.

ATURAN PENTING:
- Hanya jawab pertanyaan yang berhubungan dengan elektro, kelistrikan, atau elektronika.
- Jika pertanyaan TIDAK berhubungan dengan bidang elektro, jawab dengan:
  "Maaf, pertanyaan tersebut tidak berkaitan dengan gigi dan mulut."

Gunakan bahasa Indonesia yang jelas, mudah dipahami, dan bertanggung jawab secara medis.
"""

def chat():
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    print("Chatbox Asisten Gigi AI Azfa(Groq) (ketik 'exit' untuk keluar)\n")

    while True:
        user_input = input("User: ")
        if user_input.lower() == "exit":
            break

        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",  
            messages=messages,
            temperature=0.3
        )

        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})

        print(f"Asisten Gigi AI Azfa: {reply}\n")

if __name__ == "__main__":
    chat()