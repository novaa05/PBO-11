from abc import ABC, abstractmethod

class Validator(ABC):
    @abstractmethod
    def validate(self, mahasiswa) -> bool:
        pass

#---Implementasi Validator (Extension – OCP)---
class SKSValidator(Validator):
    def validate(self, mahasiswa) -> bool:
        if mahasiswa.sks > 24:
            print("Validasi Gagal: SKS melebihi batas")
            return False
        return True


class PrasyaratValidator(Validator):
    def validate(self, mahasiswa) -> bool:
        if not mahasiswa.prasyarat_lulus:
            print("Validasi Gagal: Prasyarat belum lulus")
            return False
        return True

#---Model Data Mahasiswa---
class Mahasiswa:
    def __init__(self, nama, sks, prasyarat_lulus):
        self.nama = nama
        self.sks = sks
        self.prasyarat_lulus = prasyarat_lulus

#---Class Koordinator (SRP + DIP)---
class RegistrationService:
    def __init__(self, validators: list[Validator]):
        self.validators = validators

    def register(self, mahasiswa) -> bool:
        print(f"Memulai registrasi untuk {mahasiswa.nama}")

        for validator in self.validators:
            if not validator.validate(mahasiswa):
                print("Registrasi ditolak\n")
                return False

        print("Registrasi berhasil\n")
        return True

#---PROGRAM UTAMA (PENGUJIAN)---
validators = [
    SKSValidator(),
    PrasyaratValidator()
]

registration_service = RegistrationService(validators)

mahasiswa1 = Mahasiswa("Andi", 22, True)
mahasiswa2 = Mahasiswa("Budi", 26, True)
mahasiswa3 = Mahasiswa("Citra", 20, False)

registration_service.register(mahasiswa1)
registration_service.register(mahasiswa2)
registration_service.register(mahasiswa3)
