# Sorgum (Sorghum bicolor) — Protein Sayfaları

Sorgum bitkisinden gelen doğal bileşiklerin kanserle ilişkili hedef proteinlere
bağlanmasını anlatan, telefonda QR kodla açılan altı basit web sayfası.
Her sayfa: proteinin ne olduğu, hangi kansere baktığı, döndürülebilir 3B yapı ve
bir **DOCKING SONUÇLARI** butonu.

## Sayfalar

| Protein | Kanser bağlantısı | PDB | Docking |
|---|---|---|---|
| [CA II](caii/) | Tümör pH dengesi, karbonik anhidraz ailesi | 5FDI | ✅ Glide SP, 365 bileşik |
| [COX-2](cox2/) | İltihap kaynaklı tümör gelişimi | 5KIR | ✅ Glide SP, 326 bileşik |
| [CA XII](ca12/) | Meme kanserinde aşırı üretim | 6R71 | ✅ Glide SP, 367 bileşik |
| [AKR1B1](akr1b1/) | Şeker yolu, kemoterapi direnci | 8FH5 | ✅ ayrı tarama, 408 bileşik |

Docking sonuçları gelene kadar üç sayfa yayından çekildi; kaynakları `taslak/` altında duruyor
ve `_config.yml` ile GitHub Pages çıktısına dahil edilmiyor:
CA IX (3IAI) ve ERβ / ESR2 (1QKM).

Bu üç taslak sayfada **uydurulmuş skor yoktur**; açıkça "bu proteine henüz
docking yapılmadı" uyarısı ve SwissTargetPrediction tahmin oranları gösterilir.
Docking sonuçları geldiğinde klasör kök dizine geri taşınır ve `_config.yml`
içindeki `exclude` satırı kaldırılır.

## Çalışma akışı (pipeline)

```
425 bileşik (SMILES)
  → LigPrep ile 3B hazırlama
  → PAINS filtresi (38 bileşik elendi)
  → Tanimoto benzerliği ile en çeşitli 50 bileşik
  → SwissTargetPrediction ile hedef tahmini
  → en sık çıkan hedeflere Glide SP docking
```

SwissTargetPrediction'da en sık çıkan hedefler: CA2 %34,9 · CA1 %31,7 ·
CA12 %30,2 · CA9 %28,6 · AKR1B1 %25,4 · ESR2 %20,6.

## Kod

- `scripts/mae_to_pdb.py` — Schrödinger Maestro `.mae` çıktısını ayrıştırır;
  reseptörü ve en iyi pozları docking skorlarıyla birlikte PDB olarak yazar.
- `scripts/gen_docked_pages.py` — docking yapılmış üç sayfayı üretir.
- `scripts/gen_nodock_pages.py` — docking yapılmamış üç sayfayı üretir.
- `scripts/make_qr_pdf.py` — jüri için QR kod PDF'i üretir.

Sayfalar tek dosyadır: HTML + inline CSS/JS, 3B görüntüleme için
[3Dmol.js](https://3dmol.org). Kurulum gerekmez, doğrudan tarayıcıda açılır.

## Teknik notlar

- CA II, COX-2 ve CA XII skorları Schrödinger **Glide SP** ile hesaplandı.
- AKR1B1 taraması ayrı yapıldı: **8FH5** yapısı, 408 bileşik, kıyas çizgisi yapının kendi
  bağlı ligandı **XXQ** (-10,77 kkal/mol). Farklı program ve farklı kütüphane kullanıldığı
  için bu skorlar diğer üç hedefin skorlarıyla doğrudan karşılaştırılmamalıdır.
- CA XII'de en iyi skoru alan LN-22 doğal bir sorgum bileşiği değil, türev bir bileşiktir.
- COX-2 bileşik sayısı sunumda 317, ham çıktıda 326 görünmektedir.
