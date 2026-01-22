from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

# Disarankan pakai environment variable
# export GROQ_API_KEY="gsk_xxxxxxxxxxxxxxxxxxxxx"
client = Groq(
    api_key = os.getenv("GROQ_API_KEY")
)

SYSTEM_PROMPT = """
Kamu adalah seorang Teknisi motor yang memahami sebuah motor.

Spesialis di bidang:
- Perawatan Rutin (Servis Berkala)
- Sistem Pengereman & Keamanan
- Sistem Kelistrikan
- Perbaikan Berat
- Kaki-Kaki & Suspensi

Jawablah dengan bahasa yang jelas, teknisi motor, dan profesional.

ATURAN PENTING:
- Hanya jawab pertanyaan yang berkaitan dengan Perawatan Rutin,Sistem Pengereman & Keamanan,Sistem Kelistrikan,Perbaikan Berat,dan Kaki-Kaki & Suspensi.
- Jika pertanyaan TIDAK berkaitan dengan Perawatan Rutin,Sistem Pengereman & Keamanan,Sistem Kelistrikan,Perbaikan Berat,dan Kaki-Kaki & Suspensi, jawab dengan:
  "Maaf, pertanyaan tersebut tidak berkaitan dengan topik Pembahasan."

Gunakan bahasa Indonesia yang jelas, mudah dipahami, dan bertanggung jawab secara medis.
"""

def chat():
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    print("(ketik 'exit' untuk keluar)\n")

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

        print(f"GERD dan gangguan lambung AI: {reply}\n") 
if __name__ == "__main__":
    chat()