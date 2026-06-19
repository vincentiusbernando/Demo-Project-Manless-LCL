from groq import Groq
from num2words import num2words
from config import GROQ_API_KEY
from agent.state import get_missing_fields
from agent.pricing import calculate_price

client = Groq(
    api_key=GROQ_API_KEY
)


def handle(session):

    missing = get_missing_fields(
        session
    )

    if len(missing) > 0:

        prompt = f"""
        Anda adalah customer service logistik.

        Data yang sudah diketahui:

        {session}

        Data yang masih kurang:

        {missing}

        Tugas:

        - Jangan minta data yang sudah ada.
        - Tanyakan hanya data yang belum ada.
        - Gabungkan beberapa pertanyaan jika masuk akal.
        - Gunakan Bahasa Indonesia yang natural.
        - Maksimal 2 kalimat.

        Contoh:

        "Baik, tujuan pengiriman sudah saya catat. Berapa berat barang dan dimensi barangnya?"
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role":"user",
                    "content":prompt
                }
            ]
        )

        return {
            "complete":False,
            "response":
                response
                .choices[0]
                .message
                .content
        }

    pricing = calculate_price(
        session
    )
    price_text = num2words(
        int(pricing["price"]),
        lang="id"
    )

    weight_text = num2words(
        int(float(session["weight"])),
        lang="id"
    )

    return {
    "complete": True,
    "response": f"""
        Baik, seluruh informasi pengiriman sudah saya terima dan berhasil saya catat.

        Barang yang akan dikirim adalah {session['cargo_type']} dengan tujuan pengiriman ke {session['destination']}. Berat barang tercatat sekitar {weight_text} kilogram.

        Dimensi barang yang saya terima adalah panjang {session['length']} meter, lebar {session['width']} meter, dan tinggi {session['height']} meter.

        Status barang berbahaya atau dangerous goods adalah {session['dangerous_goods']}.

        Berdasarkan data tersebut, estimasi biaya pengiriman yang perlu dibayarkan adalah sebesar {price_text}.

        Apabila data yang diberikan sudah sesuai, pembayaran dapat dilakukan ke nomor rekening yang tertera pada penawaran atau invoice yang akan kami kirimkan.

        Terima kasih telah menggunakan layanan pengiriman kami. Semoga proses pengiriman berjalan lancar dan kami siap membantu apabila masih ada pertanyaan lainnya.
        """
        }