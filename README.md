# Jotoast AI Studio (Tim A26-CS037)

Aplikasi pembuat konten promosi untuk UMKM Jo Toast. Pemilik mengunggah video mentah dan mengisi formulir, Gemini menyusun konsep editing, naskah, dan caption, lalu FFmpeg merender video vertikal 9:16.

## Alur

    jotoast-web -> jotoast-api -> jotoast-ai-service (Gemini)
                              -> jotoast-render-worker (FFmpeg)

| Repo | Isi | Port |
|---|---|---|
| jotoast-web | Frontend React + Vite | 5173 |
| jotoast-api | Backend Express (`/api/v1`) | 3000 |
| jotoast-ai-service | FastAPI, analisis video | 8000 |
| jotoast-render-worker | Render video | 3001 |

## Prasyarat

- Windows dengan PowerShell
- Node.js (diuji dengan v22) dan Python 3
- FFmpeg dan ffprobe ada di PATH (cek: `ffmpeg -version`)
- API key Gemini milik sendiri (Google AI Studio)

Keempat repo **harus berada dalam satu folder yang sama**, karena video dibagikan lewat `jotoast-ai-service/samples`.

## Pemasangan (sekali saja)

Jalankan dari folder induk keempat repo.

    cd jotoast-ai-service
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    Copy-Item .env.example .env
    deactivate

    cd ..\jotoast-api
    npm install
    Copy-Item .env.example .env

    cd ..\jotoast-web
    npm install

`Copy-Item` menimpa `.env` yang sudah ada. Lewati baris itu kalau `.env` sudah diisi.

### Pengaturan

`jotoast-ai-service/.env`

    GEMINI_API_KEY=isi-kunci-sendiri
    GEMINI_MODEL=gemini-3.5-flash-lite
    GEMINI_FALLBACK_MODELS=gemini-3.5-flash,gemini-3.8-flash

`jotoast-api/.env`

    JWT_SECRET=string-acak-panjang
    OWNER_USERS=username1:password1,username2:password2
    AUTH_DISABLED=false
    AI_SERVICE_URL=http://localhost:8000

`jotoast-web/.env.local` (buat sendiri)

    VITE_BASE_URL=http://localhost:3000/api/v1

File `.env` dan `.env.local` tidak boleh di-commit.

## Menjalankan (4 terminal)

| Terminal | Folder | Perintah |
|---|---|---|
| 1 | jotoast-ai-service | `.venv\Scripts\Activate.ps1` lalu `python -m uvicorn app.main:app --port 8000` |
| 2 | jotoast-render-worker | `node src/server.js` |
| 3 | jotoast-api | `npm run dev` |
| 4 | jotoast-web | `npm run dev` |

Buka http://localhost:5173, login, buat konten, tunggu sampai halaman hasil, lalu putar atau unduh videonya.

## Masalah umum

| Gejala | Penyebab dan perbaikan |
|---|---|
| `ffmpeg` tidak dikenali | Tambahkan folder `bin` FFmpeg ke PATH, lalu buka terminal baru |
| `No module named ...` | venv belum aktif |
| "Video belum tersedia" | Render worker mati atau gagal. Lihat log `[render ...]` di terminal API |
| Naskah berbunyi "Contoh naskah..." | Gemini gagal. Lihat baris `WARNING` di terminal layanan AI |
| Video tanpa suara di VS Code | Putar di browser atau pemutar Windows |

## Batasan saat ini

- Hanya berjalan lokal.
- Riwayat disimpan di memori dan hilang saat API di-restart.
- Voice-over dan musik latar belum dimasukkan ke video.
- Transisi `slide` diperlakukan sebagai `cut`.
- Teks overlay buatan AI perlu ditinjau sebelum diposting.