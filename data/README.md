# Data Directory

Folder ini digunakan untuk menyimpan:
- Sample images untuk testing
- Dataset untuk training model
- Processed data

## Struktur
```
data/
├── samples/      # Gambar contoh
├── raw/          # Dataset mentah (jangan dicommit)
├── processed/    # Dataset yang sudah diproses
└── README.md
```

## Catatan
File data yang besar sebaiknya tidak dicommit ke repository.
Gunakan .gitignore untuk mengexclude folder raw/ dan processed/.
