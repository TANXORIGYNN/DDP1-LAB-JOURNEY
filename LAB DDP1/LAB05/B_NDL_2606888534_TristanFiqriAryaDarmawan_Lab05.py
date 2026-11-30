# TODO 1: Buka file sensor_mentah.txt agar isinya dapat dibaca oleh program.
# Siapkan sebuah variabel penghitung (inisialisasi dengan nilai 0) untuk melacak 
# berapa banyak baris data cuaca yang bernilai valid dan berhasil direkap.

file_input = open("sensor_mentah.txt" , "r")
file_output = open("cuaca_rapi.txt" , "a")
file_error = open("eror.log" , "a")
count_valid = 0

pemisah = "|"

# TODO 2: Lakukan perulangan untuk membaca data dari file teks tersebut baris demi baris.
for line in file_input:
    valid = True
    new_date = ""
    new_lokasi = ""
    
    idx1 = line.find(pemisah)
    date = line[:idx1].strip()
    
    sisa = sisa[:idx1 + 1:]
    idx2 = sisa.find(pemisah)
    lokasi =  sisa[idx2].strip()
    cuaca = sisa[idx2 + 1:].strip()
    
    new_lokasi = lokasi.title()

    # Pada setiap barisnya, pisahkan data menjadi tiga komponen: Tanggal, Lokasi, dan Log Cuaca. 
    # Pemisahan dilakukan berdasarkan karakter pembatas pipa ( | ).
    # Bersihkan setiap komponen data dari spasi kosong atau karakter baris baru (newline) yang menempel 
    # di awal maupun akhir kata.Sesuaikan format teks pada komponen Lokasi agar setiap awal katanya 
    # menggunakan huruf kapital (Title Case).
    # HINT: Gunakan method find() dan string slicing.

    # TODO 3: Format Tanggal pada data mentah adalah YYYY-MM-DD (contoh: 2026-10-12).
    # Pecah komponen tanggal tersebut, lalu susun ulang urutannya agar menjadi format kalender standar, 
    # yaitu DD/MM/YYYY (contoh: 12/10/2026).
    # HINT: Mirip dengan todo sebelumnya, gunakan find() dan string slicing.
    
    idx_a = date.find("-")
    year = date[:idx_a]
    
    sisa_date = date[:idx_a + 1:]
    idx_b = sisa_date.find("-")
    month = sisa_date[:idx_b]
    day = sisa_date[idx_b + 1:]
    new_date = day + "/" + month + "/" + year
    

    # TODO 4: Lakukan pengecekan terhadap komponen Log Cuaca untuk mendeteksi data yang rusak. 
    # Data dianggap rusak jika terdapat karakter selain huruf “C”, “H”, atau “M” di dalam deretannya.
    for huruf in cuaca:
        if huruf != "C" and huruf != "H" and huruf != "M":
            valid = False

    # TODO 5: Jika data valid (tidak rusak): Lakukan kompresi Run-Length Encoding pada rentetan huruf di Log Cuaca.
    if valid:
        new_cuaca = ""
        count =  1
        for i in range(1, len(cuaca)):
            if cuaca[i] == cuaca[i - 1]:
                count += 1
            else:
                new_cuaca += str(count) + cuaca[i - 1]
                count = 1
                
        if len(cuaca) > 0:
            new_cuaca += str(count) + cuaca[-1]
            
        file_output.write(f"{new_date} - {new_lokasi}: {new_cuaca}\n")
        count_valid += 1
        
    else:
        file_error.write(f"Data rusak pada {new_date} di {new_lokasi} dengan log cuaca {cuaca}\n")
        continue

    # Jika data rusak (tidak valid): Hentikan pemrosesan untuk baris ini. Catat laporan kerusakan ke 
    # dalam file baru bernama error.log (pastikan menggunakan mode penambahan/append agar 
    # data sebelumnya tidak tertimpa).
    # Format log error: "Data rusak pada [Tanggal Baru] di [Lokasi] dengan log cuaca [Log Cuaca].'
    # Note: [Tanggal Baru] merupakan tanggal yang urutannya telah disusun ulang menjadi DD/MM/YYYY.


# TODO 6: Setelah perulangan selesai, cetak ke layar terminal total data yang berhasil diproses secara valid.
# Pastikan semua file yang telah kamu buka selama berjalannya program ditutup dengan benar untuk 
# menghindari kebocoran memori.
print(f"Total data valid: {count_valid}")

file_input.close()
file_output.close()
file_error.close()