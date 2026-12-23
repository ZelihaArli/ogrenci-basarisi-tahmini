# Öğrenci Başarısı Tahmini

Bu başlangıç seviyesi veri madenciliği projesi, çalışma saati ve derse devam yüzdesine göre bir öğrencinin geçme durumunu tahmin eder.

## Kullanılan yöntem

K En Yakın Komşu (KNN) yöntemi kullanılır. Program, yeni kayda en yakın üç eğitim kaydını bulur ve çoğunluğun durumunu tahmin olarak verir. Verilerin bir bölümü test için ayrılır. Doğru tahminlerin oranı ekrana yazdırılır.

## Çalıştırma

Python 3 gereklidir. Ek paket kurulumu gerekmez. Proje klasöründe terminali açıp çalıştırın.

```bash
python proje.py
```

Farklı bir öğrenci için örnek

```bash
python proje.py --saat 4 --devam 65
```

## Dosyalar

| Dosya | Açıklama |
| --- | --- |
| `proje.py` | Veriyi okur, böler ve tahmin yapar. |
| `ogrenci_verileri.csv` | Örnek öğrenci kayıtlarını içerir. |

## Veri hakkında

Veriler eğitim amacıyla oluşturulmuştur ve gerçek öğrencilere ait değildir. Bu küçük örnek, gerçek hayatta başarı kararı vermek için uygun değildir.
