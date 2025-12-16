class ValidatorManager:
    def validate(self, mahasiswa):
        if mahasiswa.sks > 24:
            print("SKS melebihi batas")
            return False
        elif not mahasiswa.prasyarat_lulus:
            print("Prasyarat belum lulus")
            return False
        else:
            print("Registrasi berhasil")
            return True
