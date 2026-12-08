# Latihan Docker (`latihan-docker`)

Proyek praktik DevOps Docker menggunakan aplikasi web Python (**Flask**, **psycopg**, dan **Gunicorn**) yang terhubung dengan **PostgreSQL 16** (dengan named volume persisten `pgdata_latihan`) serta **Mailpit**, diorkestrasi menggunakan **Docker Compose** dan image multi-stage (`latihan-web:multi`).

## Arsitektur & Komponen

- **Aplikasi Web (`web`)**: Dibangun menggunakan `Dockerfile` multi-stage (`builder` dan `runtime`) berbasis `python:3.12.8-slim`, berjalan sebagai user non-root `appuser`, dilayani oleh `gunicorn`, dan diekspos secara lokal di `127.0.0.1:8000`.
- **Database (`db`)**: Menggunakan image `postgres:16` dengan data tersimpan di named volume `pgdata_latihan` agar tetap aman meskipun kontainer dihapus dan dibuat ulang. Port database tidak diekspos langsung ke host/laptop.
- **Mailpit (`mailpit`)**: Layanan pengujian email lokal (`axllent/mailpit:v1.21`) dengan antarmuka web di `http://127.0.0.1:8025`.

## Struktur File Utama

- `app.py` — Aplikasi Flask dengan endpoint `/health` dan `/` (menginisialisasi/membaca tabel `catatan` di PostgreSQL).
- `requirements.txt` — Daftar dependensi Python.
- `Dockerfile` — Build multi-stage dengan user non-root `appuser`, `HEALTHCHECK`, dan `gunicorn`.
- `.dockerignore` — Mengecualikan file/folder yang tidak perlu masuk ke konteks build Docker (seperti `.git` dan `.env`).
- `compose.yaml` — Definisi layanan `db`, `mailpit`, dan `web` beserta `healthcheck` dan volume `pgdata_latihan`.
- `.env.example` — Contoh variabel lingkungan (tanpa kredensial asli).
- `.gitignore` — Mencegah file sensitif seperti `.env` serta cache/virtual environment ter-commit ke Git.

## Cara Menjalankan

1. **Siapkan environment**
   Salin `.env.example` menjadi `.env`, lalu isi `DB_PASSWORD` sesuai kebutuhan (jangan commit `.env` ke repositori):

   ```bash
   cp .env.example .env
   ```

2. **Siapkan volume PostgreSQL**

   ```bash
   docker volume create pgdata_latihan
   ```

3. **Jalankan stack dengan Docker Compose**
   ```bash
   docker compose up -d --build
   docker compose ps
   ```
   Pastikan seluruh layanan (`db`, `mailpit`, dan `web`) mencapai status `healthy`.

## Pengujian & Verifikasi

- **Cek health endpoint:**
  ```bash
  curl -i [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)
  ```
- **Cek endpoint utama & jumlah baris tabel `catatan`:**
  ```bash
  curl -i [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
  ```
- **Akses Mailpit Web UI (lokal):**
  Buka `http://127.0.0.1:8025` di browser.

## Pembersihan Cache & Cek Ruang Disk

Setelah selesai pengujian, bersihkan build cache yang tidak terpakai tanpa menghapus volume data `pgdata_latihan`:

```bash
docker builder prune -f
docker system df
```
