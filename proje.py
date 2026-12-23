import argparse
import csv
import math
import random
from collections import Counter
from pathlib import Path


def verileri_oku():
    dosya = Path(__file__).with_name('ogrenci_verileri.csv')
    with dosya.open(encoding='utf-8', newline='') as dosya:
        return [
            (float(satir['calisma_saati']), float(satir['devam_yuzdesi']), satir['durum'])
            for satir in csv.DictReader(dosya)
        ]


def veriyi_bol(veriler):
    # Her iki durumdan da bazı kayıtları test için ayırır.
    egitim, test = [], []
    rastgele = random.Random(42)
    for durum in ('Kaldi', 'Gecti'):
        grup = [satir for satir in veriler if satir[2] == durum]
        rastgele.shuffle(grup)
        test.extend(grup[:3])
        egitim.extend(grup[3:])
    return egitim, test


def tahmin_et(saat, devam, egitim, k=3):
    # İki özelliği benzer ölçeğe getirir ve en yakın k kaydı bulur.
    en_buyuk_saat = max(satir[0] for satir in egitim)
    uzakliklar = []
    for eski_saat, eski_devam, durum in egitim:
        uzaklik = math.hypot((saat - eski_saat) / en_buyuk_saat,
                             (devam - eski_devam) / 100)
        uzakliklar.append((uzaklik, durum))
    uzakliklar.sort(key=lambda kayit: kayit[0])
    komsular = [durum for _, durum in uzakliklar[:k]]
    return Counter(komsular).most_common(1)[0][0]


def main():
    parser = argparse.ArgumentParser(description='Basit öğrenci başarısı tahmini')
    parser.add_argument('--saat', type=float, default=6, help='Günlük çalışma saati')
    parser.add_argument('--devam', type=float, default=85, help='Devam yüzdesi (0-100)')
    args = parser.parse_args()
    if not math.isfinite(args.saat) or args.saat < 0 or not 0 <= args.devam <= 100:
        parser.error('Saat sıfır veya daha büyük, devam yüzdesi 0-100 arasında olmalı.')

    veriler = verileri_oku()
    egitim, test = veriyi_bol(veriler)
    dogru = sum(tahmin_et(saat, devam, egitim) == durum for saat, devam, durum in test)
    print('Toplam kayıt:', len(veriler))
    print('Eğitim kayıtları:', len(egitim))
    print('Test kayıtları:', len(test))
    print(f'Doğruluk: %{100 * dogru / len(test):.1f} ({dogru}/{len(test)})')
    sonuc = tahmin_et(args.saat, args.devam, egitim)
    print(f'Yeni öğrenci için tahmin: {sonuc}')


if __name__ == '__main__':
    main()
