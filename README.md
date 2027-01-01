# Reels Defteri

Python (`list`, `while`, `for`, `enumerate`) ile hazırlanmış terminal tabanlı Reels fikir ve durum defteri.
# Reels Defteri

Python ile hazırlanmış, terminal üzerinden çalışan basit bir Reels fikir ve durum takip uygulaması (`reels-defteri.py`).

## Özellikler
- **Ekleme (`1`):** Video konusu, süresi (saniye) ve durumunu listelere ekler.
- **Listeleme (`2`):** Kayıtları sıra numarası, süre ve durum bilgisiyle `enumerate` kullanarak ekrana yazar.
- **Güncelleme (`3`):** Seçilen sıra numarasındaki kaydın durumunu günceller.
- **Silme (`4`):** Seçilen sıra numarasındaki kaydı tüm listelerden kaldırır.
- **Çıkış (`0`):** Menü döngüsünü sonlandırır.

## Kullanılan Yapılar
- `list` (`konular`, `sureler`, `durumlar`)
- `while True` menü döngüsü
- `if / elif / else` kontrolleri
- `for` ve `enumerate`

## Çalıştırma
```bash
python3 reels-defteri.py
