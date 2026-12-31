# android_vendor_infinix_X6851

Vendor tree / ekstraksi blob stock untuk **Infinix NOTE 40 Pro 5G (X6851, MT6855, Android 16)** target **LineageOS 23**.

## Status

- Metadata OTA `.160` sudah selesai diekstrak (lihat workflow `extract-meta.yml`).
- Makefile blobs (`Android.bp`, `Android.mk`, `X6851-vendor.mk`, `BoardConfigVendor.mk`) di-generate oleh workflow `extract-blobs.yml`.
- Blob mentah (`proprietary/`, ±2,46 GB) **tidak di-commit ke git** karena melewati batas aman ukuran repo GitHub. Blob disimpan sebagai aset GitHub Release `blobs-16.3.0.160` dalam potongan `blobs-160.tar.zst.part-*` (< 1,4 GiB) + `SHA256SUMS`.

## Workflow

### 1. `Ekstrak metadata OTA X6851` (`.github/workflows/extract-meta.yml`)

Sudah dijalankan. Menghasilkan artifact `meta-160` berisi daftar file, config penting, dan hash image.

### 2. `Ekstrak blob vendor X6851` (`.github/workflows/extract-blobs.yml`)

Jalankan manual (`workflow_dispatch`) di tab Actions. Alur:

1. Unduh OTA full `.130` + incremental `.160`.
2. Patch image `vendor` dan `odm` ke `.160`.
3. `fsck.erofs --extract` ke `dump/vendor` dan `dump/odm`.
4. Jalankan Lineage `extract-utils` dengan `extract-files.py` + `proprietary-files.txt` dari `keiwxsh/android_device_infinix_X6851`.
5. Kompres `proprietary/` jadi `blobs-160.tar.zst.part-*` dan upload ke GitHub Release `blobs-16.3.0.160`.
6. Commit `Android.bp`, `Android.mk`, `X6851-vendor.mk`, `BoardConfigVendor.mk` ke `main`.

## Cara pakai di build lokal

```bash
git clone -b main https://github.com/keiwxsh/android_vendor_infinix_X6851 vendor/infinix/X6851
cd vendor/infinix/X6851
scripts/fetch-blobs.sh            # default tag blobs-16.3.0.160
```

`fetch-blobs.sh` butuh `gh` yang sudah login dan `zstd`. Setelah selesai, `proprietary/vendor` dan `proprietary/odm` siap dipakai build LineageOS.

## Catatan

- `proprietary-files.txt` ada di device tree; file yang di-generate build (build.prop, SELinux stock, VINTF manifest/matrix utama, fstab) serta `vndservicemanager` tidak diambil sebagai blob.
- Dua symlink direktori absolut stock (`/odm/bin/crossbuild/DataSet/SQLiteModule/db` dan `/vendor/etc/imgsensor/mt6855`) belum masuk `proprietary-files.txt`; perlu ditangani terpisah saat bring-up.
- Fixup ELF/Android 16 belum ditambahkan di `extract-files.py`; validasi error dependency dilakukan setelah build pertama.
