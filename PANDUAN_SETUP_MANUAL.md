# 📚 Panduan Lengkap Setup Manual & Konfigurasi Proyek (PGABL)

Dokumen ini berisi panduan komprehensif mengenai seluruh konfigurasi, token, API key, dan persiapan manual yang perlu Anda lakukan sebelum menjalankan atau mengirimkan (*submit*) proyek **Fine-tuned Chatbot Tim Legal berbasis RAG (PGABL)**.

---

## 🛑 Peringatan Kritis dari Aturan Submission
Berdasarkan kriteria penilaian proyek akhir Dicoding, terdapat aturan tegas mengenai pengelolaan rahasia/token:
> [!WARNING]
> **Aturan Penolakan Submission (Poin 9):**
> *"Tidak menyembunyikan atau tidak menggunakan environment variables untuk menyimpan API Key seperti Hugging Face Token."*
> 
> **Artinya:** Anda **DILARANG KERAS** menuliskan token/API key secara langsung (*hardcoded/plain text*) di dalam sel kode Jupyter Notebook (misalnya: `login(token="hf_xxxxx")`). Anda **WAJIB** menggunakan fitur rahasia lingkungan (*environment variables* / Google Colab Secrets).

---

## 🔑 1. Hugging Face Token (`HF_TOKEN`)

### Mengapa Token Ini Dibutuhkan?
1. **Mengunduh Model & Dataset:** Digunakan untuk mengunduh model dasar (*base model*) seperti `Qwen/Qwen2.5-3B-Instruct` (via Unsloth) dan dataset `Ichsan2895/alpaca-gpt4-indonesian`.
2. **Mengunggah Model Hasil Training:** Digunakan untuk mengunggah (*push to hub*) model hasil Supervised Fine-Tuning (SFT) dan Reinforcement Learning (GRPO) ke akun Hugging Face Anda (contoh: `AmalAkbar/qwen2.5-3b-indonesian-legal-sft` dan `AmalAkbar/qwen2.5-3b-indonesian-legal-grpo`).

### Cara Mendapatkan `HF_TOKEN`:
1. Buka situs [Hugging Face](https://huggingface.co/) dan login ke akun Anda.
2. Klik foto profil Anda di pojok kanan atas, lalu pilih **Settings**.
3. Pada panel sebelah kiri, klik menu **Access Tokens**.
4. Klik tombol **Create new token** (atau **New token**).
5. Beri nama token, misalnya: `PGABL_Submission_Token`.
6. **PILIH PERMISSIONS (Sangat Penting!):**
   * Pilih tipe **Write** (atau *Fine-grained* dengan izin `write/push` ke hub).
   * *Jangan pilih Read-only!* Jika menggunakan *Read-only*, proses pengunggahan model hasil fine-tuning akan gagal (*Permission Denied*).
7. Klik **Create token**, lalu salin (*copy*) token yang diawali dengan huruf `hf_...` dan simpan di tempat yang aman.

---

## 📈 2. Weights & Biases API Key (`WANDB_API_KEY`)

### Mengapa API Key Ini Dibutuhkan?
* **Pencatatan Eksperimen (*Logger*):** Proyek ini menggunakan library `wandb` untuk merekam dan memantau metrik pelatihan secara *real-time* (seperti *training loss*, *learning rate*, skor evaluasi ROUGE/NLTK, dan metrik *reward* pada GRPO).
* Parameter `report_to="wandb"` pada `SFTTrainer` dan `GRPOTrainer` memerlukan autentikasi WandB yang valid.

### Cara Mendapatkan `WANDB_API_KEY`:
1. Kunjungi situs [Weights & Biases (WandB)](https://wandb.ai/).
2. Lakukan *Sign Up* atau *Sign In* menggunakan Akun Google, GitHub, atau email Anda.
3. Setelah login, buka halaman [WandB Authorize / API Keys](https://wandb.ai/authorize) (atau klik ikon profil -> **User Settings** -> **API Keys**).
4. Salin (*copy*) API Key Anda (berupa 40 karakter alfanumerik panjang).

---

## 🛡️ 3. Setup Token di Google Colab (Colab Secrets)

Agar token Anda tidak bocor dan memenuhi syarat pengumpulan (Poin 9), lakukan setup manual berikut pada setiap notebook Anda (`Fine-tuning_...ipynb`, `GRPO_...ipynb`, dan `RAG_...ipynb`):

### Langkah-langkah Konfigurasi:
1. Buka notebook Anda di **Google Colab**.
2. Perhatikan sidebar di sebelah kiri layar Colab, klik ikon **Kunci (Secrets)** 🔑.
3. Klik tombol **+ Add new secret** (Tambahkan rahasia baru).
4. **Tambahkan Rahasia Hugging Face:**
   * **Name:** `HF_TOKEN` *(wajib huruf besar semua persis seperti ini)*
   * **Value:** Tempelkan token Hugging Face Anda (`hf_...`).
   * **Toggle Notebook Access:** Aktifkan (geser ke kanan menjadi biru) pada opsi **"Notebook access"** agar notebook ini diizinkan membaca rahasia tersebut.
5. **Tambahkan Rahasia WandB:**
   * **Name:** `WANDB_API_KEY` *(wajib huruf besar semua)*
   * **Value:** Tempelkan API Key WandB Anda.
   * **Toggle Notebook Access:** Aktifkan opsi **"Notebook access"**.

### Implementasi Kode di Notebook:
Di dalam notebook (sel konfigurasi awal), pastikan kodenya menggunakan `userdata` dari Colab seperti berikut:
```python
import os
from google.colab import userdata
from huggingface_hub import login
import wandb

# Mengambil token dari Colab Secrets secara aman
os.environ["HF_TOKEN"] = userdata.get('HF_TOKEN')
os.environ["WANDB_API_KEY"] = userdata.get('WANDB_API_KEY')

# Login HuggingFace & WandB
login(token=os.environ["HF_TOKEN"])
wandb.login(key=os.environ["WANDB_API_KEY"])
print("✅ Autentikasi HuggingFace & WandB Berhasil!")
```

---

## ⚙️ 4. Setup Manual Hardware & Lingkungan Runtime

### A. Aktifkan GPU di Google Colab
Karena proyek ini melatih model LLM (*Large Language Model*) 3B parameter dengan metode LoRA/Unsloth dan GRPO, Anda **tidak dapat menggunakan CPU biasa**.
* **Cara Mengaktifkan:**
  1. Di menu atas Colab, klik **Runtime** -> **Change runtime type**.
  2. Pada bagian **Hardware accelerator**, pilih **T4 GPU** (atau A100/L4 jika Anda memiliki akun Colab Pro).
  3. Klik **Save**.

### B. Manajemen Memori GPU (VRAM)
> [!TIP]
> **Tips & Trik Dicoding Poin 2:**
> Hindari memuat ulang model berulang kali saat melakukan eksperimen pada satu Notebook yang sama. Jika Anda ingin mengganti model atau mengulang eksperimen dari awal, **sangat disarankan untuk me-restart runtime** (`Runtime -> Restart session` atau `Ctrl+M .`) agar memori VRAM GPU lama dibersihkan dan tidak terjadi error *Out of Memory* (OOM).

---

## 📂 5. Setup Manual Berkas Proyek & Persiapan Submit

Sebelum Anda memaketkan dan mengumpulkan submission, periksa poin-poin checklist manual berikut:

### A. Folder `Knowledge RAG/`
Pastikan pada notebook RAG, folder `Knowledge RAG/` berisi tepat 4 berkas PDF regulasi wajib:
1. `PP Nomor 5 Tahun 2021.pdf`
2. `PP Nomor 35 Tahun 2021.pdf`
3. `PP Nomor 51 Tahun 2023.pdf`
4. `UU Nomor 6 Tahun 2023.pdf`
*(Catatan: Mengurangi atau menambahkan dokumen lain akan menyebabkan submission ditolak sesuai Aturan Poin 5).*

### B. Pengaturan Akses Model Hugging Face (Wajib Public!)
Setelah proses *fine-tuning* selesai dan model diunggah ke Hugging Face Hub:
* Buka repositori model Anda di Hugging Face (misal: `https://huggingface.co/AmalAkbar/qwen2.5-3b-indonesian-legal-sft`).
* Masuk ke tab **Settings** repositori tersebut.
* Pastikan visibilitas repositori diatur ke **Public**, bukan *Private*.
> [!IMPORTANT]
> **Aturan Penolakan Poin 8:** Jika tautan model bersifat *Private*, salah ketik, atau tidak disertakan di `link_huggingface.txt`, maka submission otomatis ditolak karena reviewer tidak dapat menguji model Anda!

### C. Memastikan Output Notebook Terekam
* Sesuai Aturan Poin 3, dokumen notebook **wajib dijalankan terlebih dahulu sampai selesai** sebelum diunduh/disimpan, sehingga seluruh *output print*, grafik pelatihan, dan hasil inferensi sel kode terekam dan bisa dibaca oleh reviewer.

### D. Menjalankan Script Pemaketan Submission
Setelah semua file dan notebook siap serta disimpan:
1. Buka terminal di direktori proyek (`c:\laragon\www\PGABL`).
2. Jalankan script pembuat paket zip dengan perintah:
   ```bash
   python package_submission.py
   ```
3. Script akan otomatis memvalidasi kelengkapan berkas (`.ipynb`, `requirements.txt`, `link_huggingface.txt`, dan folder `Knowledge RAG/`) serta membuat berkas zip baru dengan format `PGABL_MuhammadIkhlasulAmalAkbar.zip`.

---

## 📋 Ringkasan Checklist Setup Manual

| Item Setup | Lokasi / Tools | Keterangan & Status Wajib |
| :--- | :--- | :--- |
| **Token Hugging Face (`HF_TOKEN`)** | [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) | Wajib jenis **Write**. Disimpan di Colab Secrets. |
| **API Key WandB (`WANDB_API_KEY`)** | [wandb.ai/authorize](https://wandb.ai/authorize) | Wajib untuk logging training loss & reward GRPO. |
| **Colab Secrets (Environment Var)** | Google Colab Sidebar (Ikon 🔑) | Wajib! Mengamankan token dari paparan publik. |
| **Hardware Accelerator GPU** | Colab `Runtime -> Change runtime` | Wajib GPU T4 / A100 untuk Unsloth & GRPO. |
| **Visibilitas Model Hub** | Hugging Face Repo Settings | Wajib diatur ke **Public** agar bisa dinilai reviewer. |
| **Paket Berkas Akhir (`.zip`)** | Script `package_submission.py` | Dijalankan manual saat akhir sebelum kirim ke Dicoding. |
