import hashlib


class OnlinePlatforma:
    jami_foydalanuvchilar = 0
    jami_kurslar = 0

    def __init__(self, ism, email, parol):
        self.ism = ism
        self.email = email
        self.__parol = None
        self.parol = parol
        OnlinePlatforma.jami_foydalanuvchilar += 1

    @property
    def parol(self):
        return "Parol maxfiy saqlanadi!"

    @parol.setter
    def parol(self, yangi_parol):
        if len(yangi_parol) >= 8:
            self.__parol = yangi_parol
            print(f"Muvaffaqiyatli: {self.ism} uchun parol o'rnatildi.")
        else:
            print(f"Xato: {self.ism} uchun parol kamida 8 ta belgi bo'lishi kerak!")

    def bosh_sahifa(self):
        raise NotImplementedError("Subklasslar ushbu metodni amalga oshirishi shart!")

    @staticmethod
    def sertifikat_kodi(ism, kurs):
        kod_manbasi = f"{ism}-{kurs}"
        unikal_kod = hashlib.md5(kod_manbasi.encode()).hexdigest()[:10].upper()
        return f"SERT-{unikal_kod}"

    @classmethod
    def platform_statistikasi(cls):
        print("\n--- Platforma Umumiy Hisoboti ---")
        print(f"Jami foydalanuvchilar: {cls.jami_foydalanuvchilar}")
        print(f"Platformadagi jami kurslar: {cls.jami_kurslar}")
        print("---------------------------------\n")


class Oquvchi(OnlinePlatforma):
    def __init__(self, ism, email, parol):
        super().__init__(ism, email, parol)
        self.kurslarim = []
        self.progress = 0

    def kurs_sotib_ol(self, kurs_nomi):
        self.kurslarim.append(kurs_nomi)
        print(f"{self.ism} '{kurs_nomi}' kursiga yozildi.")

    def bosh_sahifa(self):
        print(f"\nO'quvchi sahifasi: {self.ism}")
        print(f"Kurslaringiz: {', '.join(self.kurslarim) if self.kurslarim else 'Hozircha kurslar yo\'q'}")
        print(f"Umumiy progress: {self.progress}%")


class Oqituvchi(OnlinePlatforma):
    def __init__(self, ism, email, parol):
        super().__init__(ism, email, parol)
        self.kurslarim = []
        self.o_quvchilar_soni = 0

    def kurs_yaratish(self, kurs_nomi):
        self.kurslarim.append(kurs_nomi)
        OnlinePlatforma.jami_kurslar += 1
        print(f"Yangi kurs yaratildi: {kurs_nomi}")

    def bosh_sahifa(self):
        print(f"\nO'qituvchi ish stoli: {self.ism}")
        print(f"Siz o'tayotgan kurslar: {', '.join(self.kurslarim)}")
        print(f"Jami o'quvchilaringiz: {self.o_quvchilar_soni} ta")


ustoz = Oqituvchi("Anvar Narzullayev", "anvar@edu.uz", "python123")
ustoz.kurs_yaratish("Python Dasturlash")
ustoz.o_quvchilar_soni = 150


talaba = Oquvchi("Asilbek", "asil@mail.com", "parol12345")
talaba.kurs_sotib_ol("Python Dasturlash")
talaba.progress = 45


ustoz.bosh_sahifa()
talaba.bosh_sahifa()


print(f"\nSertifikat kodi: {OnlinePlatforma.sertifikat_kodi(talaba.ism, 'Python')}")
OnlinePlatforma.platform_statistikasi()
