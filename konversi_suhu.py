# =========================
# konversi_suhu.py
# Modul fungsi konversi suhu
# =========================
def konversi_suhu(nilai, dari, ke):
    dari = dari.lower()
    ke = ke.lower()
    satuan_valid = ['c', 'f', 'k', 'r']

    if dari not in satuan_valid or ke not in satuan_valid:
        return "Error: Satuan tidak valid. Gunakan 'c', 'f', 'k', atau 'r'."

    if dari == 'k' and nilai < 0:
        return "Error: Suhu Kelvin tidak boleh negatif."

    if dari == ke:
        return float(nilai)

    nilai_celsius = 0
    if dari == 'c':
        nilai_celsius = nilai
    elif dari == 'f':
        nilai_celsius = (nilai - 32) * 5/9
    elif dari == 'k':
        nilai_celsius = nilai - 273.15
    elif dari == 'r':
        nilai_celsius = nilai * 5/4

    hasil = 0
    if ke == 'c':
        hasil = nilai_celsius
    elif ke == 'f':
        hasil = (nilai_celsius * 9/5) + 32
    elif ke == 'k':
        hasil = nilai_celsius + 273.15
    elif ke == 'r':
        hasil = nilai_celsius * 4/5

    return hasil