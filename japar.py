nama = {
    "nama": "Iqbal",
    "nim": "25SA21A040",
    "Jurusan": "Sistem Informasi",
    "Nilai":  50
}
if nama['Nilai'] >= 80:
    nama['Status'] = 'Lulus'
else :
    nama['Status'] = 'Tidak Lulus'

nama["nim"]="25sa21a040"
del nama["Jurusan"]

for i in nama:
    print(i, nama[i])