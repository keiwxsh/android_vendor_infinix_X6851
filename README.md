# android_vendor_infinix_X6851

Vendor tree / ekstraksi blob stock untuk **Infinix NOTE 40 Pro 5G (X6851, MT6855, Android 16)** target **LineageOS 23**.

## Status

Tahap awal: ekstraksi full OTA `16.3.0.130SP08` + incremental `16.3.0.160SP02` untuk mendapatkan metadata partisi (`system`, `system_ext`, `product`, `vendor`, `odm`, `vendor_boot`, `*_dlkm`).

## Workflow

- `Ekstrak metadata OTA X6851` (`.github/workflows/extract-meta.yml`)
  - unduh full OTA + incremental
  - patch partisi ke `.160`
  - upload artifact `meta-160` berisi:
    - daftar file tiap partisi (`files-*.tsv`: path, ukuran, mode, sha256)
    - file config penting (`configs/*`: build.prop, VINTF manifest/matrix, fstab, init rc, sepolicy contexts, dll)
    - hash/ukuran image partisi
