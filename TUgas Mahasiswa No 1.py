class Mahasiswa :
    def __init__(self, nama, kelas, nim, program_studi, fakultas, kampus):
        self.nama = nama
        self.kelas = kelas
        self.nim = nim 
        self.program_studi = program_studi
        self.fakultas = fakultas
        self.kampus = kampus

    def display(self) :
        print("=== Data Mahasiswa ===")
        print(f"Nama          : {self.nama}")
        print(f"kelas         : {self.kelas}")
        print(f"NIM           : {self.nim}")
        print(f"Program_Studi : {self.program_studi}")
        print(f"Fakultas      : {self.fakultas}")
        print(f"Kampus        : {self.kampus}")

# Membuat Objek Mahasiswa
mhs1 = Mahasiswa("Randy Pradana Bintang","2024 A","24091397018","Manajemen Informatika","Vokasi", "Universitas Negeri Surabaya")

#Menampilkan data mahasiswa
mhs1.display() 