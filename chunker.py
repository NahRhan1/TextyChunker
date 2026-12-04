import re

class SmartTextChunker:
    def __init__(self, chunk_size: int = 15, overlap: int = 4):
        if overlap >= chunk_size:
            raise ValueError("Nilai overlap harus lebih kecil dari chunk_size")
        self.chunk_size = chunk_size
        self.overlap = overlap

    def bersihkan_teks(self, teks: str) -> str:
        teks_bersih = re.sub(r'\s+', ' ', teks).strip()
        return teks_bersih

    def pecah_dokumen(self, teks: str) -> list[dict]:
        teks_bersih = self.bersihkan_teks(teks)
        kata_kata = teks_bersih.split(' ')
        
        hasil_chunks = []
        langkah = self.chunk_size - self.overlap
        index_chunk = 1

        for i in range(0, len(kata_kata), langkah):
            potongan = kata_kata[i : i + self.chunk_size]
            if not potongan:
                break
            
            teks_potongan = ' '.join(potongan)
            hasil_chunks.append({
                "chunk_id": index_chunk,
                "jumlah_kata": len(potongan),
                "konten": teks_potongan
            })
            index_chunk += 1

            if i + self.chunk_size >= len(kata_kata):
                break

        return hasil_chunks

if __name__ == "__main__":
    artikel_ai = (
        "Retrieval-Augmented Generation atau RAG adalah teknik yang menggabungkan "
        "pencarian informasi dari basis pengetahuan eksternal dengan kemampuan generasi "
        "teks pada Large Language Model. Sebelum dokumen disimpan ke dalam database vektor, "
        "teks panjang harus dipecah menjadi bagian kecil atau chunks dengan sedikit overlap "
        "agar konteks antar kalimat tetap terjaga secara utuh dan akurat."
    )

    chunker = SmartTextChunker(chunk_size=15, overlap=4)
    daftar_chunk = chunker.pecah_dokumen(artikel_ai)

    print(f"Total potongan dokumen: {len(daftar_chunk)}\n")
    for item in daftar_chunk:
        print(f"[Chunk {item['chunk_id']} | {item['jumlah_kata']} kata]: {item['konten']}")