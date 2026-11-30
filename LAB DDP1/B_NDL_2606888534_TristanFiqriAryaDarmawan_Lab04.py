# =====================================================================
# Nama  : Tristan Fiqri Arya Darmawan
# NPM   : 2606888534
# Kelas : DDP-B
# =====================================================================
# Kerjakan setiap TODO di bawah sesuai dengan spesifikasi soal Lab 04.
# =====================================================================

print("=== POUPET SIMULATOR ===")

# Inisialisasi status awal PouPet
kenyang = 40
mood = 40

# Loop utama
while True:
    makanan = input("Beri makan PouPet: ")

    # TODO 1: Cek apakah input adalah kata "TIDUR".
    #         Jika ya, cetak "Poupet tertidur pulas... Sampai jumpa!"
    #         lalu hentikan perulangan (break).
    
    if makanan.upper() == "TIDUR":
        print("Poupet tertidur pulas... Sampai jumpa!")
        break
        

    # TODO 2: Hitung efek setiap karakter terhadap status kenyang dan mood:
    #          - Huruf vokal: kenyang +5 poin
    #          - Huruf konsonan: mood +3 poin
    #          - Non-alfabet (termasuk spasi): kenyang -5 poin dan mood -5 poin
    makanan_bersih = ""

    for char in makanan:
        if char.upper() in "aiueo" or "AIUEO":
            kenyang += 5
        elif char.lower() in "abcdefghijklmnopqrstuvwxyz":
            mood += 3
            makanan_bersih 
        else:
            kenyang -= 5
            mood -= 5
            makanan_bersih = ""
        if makanan_bersih == "":
            print("Makanan di piring: (piring kosong, semua dibuang)")
        else:
            print(f"Makanan di piring: {makanan_bersih} ")


    makanan_bersih = ""
    # TODO 3: Lakukan pembersihan makanan ke dalam variabel penampung string bersih:
    #          - Huruf vokal diubah menjadi huruf kapital
    #          - Huruf konsonan diubah menjadi huruf kecil
    #          - Non-alfabet (termasuk spasi) dibuang


    # HINT: TODO 2 dan TODO 3 dapat digabung dalam satu perulangan (loop)
    #       yang sama karena logika pengecekan jenis karakternya identik.


    # TODO 4: Cetak status makanan di piring:
    #         - Jika string bersih kosong:
    #           "Makanan di piring: (piring kosong, semua dibuang)"
    #         - Jika tidak kosong:
    #           "Makanan di piring: [string bersih]"
    if makanan_bersih == "":
        print("Makanan di piring: (piring kosong, semua dibuang)")
    else:
        print(f"Makanan di piring: {makanan_bersih} ")
                 
    if len(makanan_bersih >= 3):
        for i in range(o, len(makanan_bersih)):

    # TODO 5: Cek kemunculan huruf alfabet yang sama secara berurutan minimal 3 kali
    #         pada nama makanan yang sudah dibersihkan.
    #         Jika terdeteksi, kurangi mood sebanyak 15 poin dan cetak:
    #         "Huwek! Terlalu banyak huruf berulang"
    # HINT: Lakukan perulangan dengan variabel penghitung berurutan,
    #       lalu segera 'break' saat hitungan mencapai 3.
    if len(makanan_bersih) > 3:
        for i in range(len(makanan_bersih) - 3):
            if makanan_bersih[1] == makanan_bersih[i+1] and makanan_bersih[i+1]
            mood -= 15
            print("Huwek! Terlalu banyak huruf berulang")
            break

    # TODO 6: Cek apakah string bersih merupakan palindrom (panjang minimal 2 karakter).
    #         Bentuk string terbalik menggunakan perulangan (dilarang menggunakan [::-1]).
    #         Jika palindrom, tambah mood sebanyak 20 poin dan cetak:
    #         "NYAM! Palindrom [string bersih] lezat!"
    # HINT: Karena dilarang menggunakan slicing [::-1], bisa susun string terbalik secara manual
    #       melalui loop dengan pola `terbalik = char + terbalik`, lalu bandingkan jika panjang string minimal 2.

    
        
   

    # TODO 7: Cetak progress bar dan nilai status terbaru untuk kenyang dan mood.
    #         Format: "Kenyang: [####------] [kenyang]/100 | Mood: [####------] [mood]/100"
    # HINT: Manfaatkan operator perkalian string untuk membuat progress bar.
    bar_kenyang = "#"(kenyang//10)
    bar_mood = "#"(mood//10)
    print(f"Kenyang: [{bar_kenyang}] {kenyang}/100 | Mood: [{bar_mood}] {mood}/100")
    
    if kenyang <= 0 and mood <= 0:
        print("Game Over! PouPet kelaparan dan marah")
        break
    elif kenyang <= 0:
        print("Game Over! PouPet kelaparan")
        break
    elif mood <= 0:
        print("Game Over! PouPet marah")
        break