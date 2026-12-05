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
| [CA IX](ca9/) | Oksijensiz tümör bölgeleri | 3IAI | ❌ henüz yapılmadı |
| [AKR1B1](akr1b1/) | Şeker yolu, kemoterapi direnci | 1US0 | ❌ henüz yapılmadı |
| [ERβ / ESR2](esr2/) | Hormona duyarlı kanserler | 1QKM | ❌ henüz yapılmadı |

Docking yapılmamış üç sayfada **uydurulmuş skor yoktur**; onun yerine açıkça
"bu proteine henüz docking yapılmadı" uyarısı ve SwissTargetPrediction
tahmin oranları gösterilir.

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

Sayfalar tek dosyadır: HTML + inline CSS/JS, 3B görüntüleme için
[3Dmol.js](https://3dmol.org). Kurulum gerekmez, doğrudan tarayıcıda açılır.

## Teknik notlar

- Bağlanma skorları Schrödinger **Glide SP** ile hesaplandı; AutoDock Vina veya
  SwissDock skorlarıyla doğrudan karşılaştırılamaz.
- CA XII'de en iyi skoru alan LN-22 doğal bir sorgum bileşiği değil, türev bir bileşiktir.
- COX-2 bileşik sayısı sunumda 317, ham çıktıda 326 görünmektedir.
