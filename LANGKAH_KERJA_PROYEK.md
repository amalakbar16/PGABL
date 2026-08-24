# 🚀 Alur Kerja Proyek dari Awal hingga Siap Dikumpulkan (PGABL)

Dokumen ini merupakan panduan langkah demi langkah (*step-by-step*) pengerjaan proyek akhir **Fine-tuned Chatbot Tim Legal berbasis RAG** dari tahap awal hingga pemaketan berkas akhir siap kirim ke platform Dicoding. *(Catatan: Tahap setup token Hugging Face & API Key WandB tidak dimasukkan dalam panduan ini karena diasumsikan sudah selesai dilakukan).*

---

## 🗺️ Gambaran Umum Alur Pengerjaan

```mermaid
graph TD
    A[Tahap 1: Eksekusi Notebook Fine-Tuning SFT] --> B[Tahap 2: Eksekusi Notebook GRPO Reinforcement Learning]
    B --> C[Tahap 3: Eksekusi Notebook RAG Sistem Hukum]
    C --> D[Tahap 4: Verifikasi Tautan & Visibilitas Model HF]
    D --> E[Tahap 5: Audit Output Notebook]
    E --> F[Tahap 6: Pemaketan ZIP & Pengumpulan]
```

---

## 📍 Tahap 1: Pengerjaan & Eksekusi Notebook Fine-Tuning (SFT)
**Berkas Target:** `Fine-tuning_submission_PGABL_MuhammadIkhlasulAmalAkbar.ipynb`

Pada tahap ini, Anda melatih model dasar (*base model*) `Qwen/Qwen2.5-3B-Instruct` agar memahami domain hukum Indonesia menggunakan teknik LoRA (*Low-Rank Adaptation*) melalui Unsloth.

### Langkah Kerja:
1. **Buka Notebook di Google Colab / Lingkungan GPU:**
   * Pastikan runtime menggunakan accelerator **GPU T4** (atau A100/L4).
2. **Jalankan Sel Preparasi & Dataset:**
   * Unduh dataset hukum `Ichsan2895/alpaca-gpt4-indonesian`.
   * Lakukan *mapping* ke dalam standar **Chat Template** (misalnya format Llama-3 atau ChatML).
   * ⚠️ **Poin Wajib:** Pastikan sel kode yang menampilkan *output print* dari **1 baris contoh dataset yang sudah terformat lengkap dengan token spesial** menghasilkan output yang jelas.
3. **Proses Pelatihan (Training SFT):**
   * Konfigurasikan `SFTTrainer` dengan parameter logging `report_to="wandb"`.
   * Jalankan sel training hingga selesai. Biarkan grafik penurunan loss (*training loss*) tercatat dan terekam di layar notebook.
4. **Pengujian Inferensi (Before vs After):**
   * Jalankan sel komparasi untuk melihat perbedaan kualitas jawaban model sebelum dan sesudah di-finetune pada pertanyaan hukum.
5. **Penyimpanan & Pengunggahan Model ke Hub:**
   * Eksekusi sel terakhir untuk menyimpan model LoRA ke format 16-bit/4-bit dan mengunggahnya (*push to hub*) ke akun Hugging Face Anda dengan nama repositori, misalnya: `AmalAkbar/qwen2.5-3b-indonesian-legal-sft`.

---

## 📍 Tahap 2: Pengerjaan Notebook Reinforcement Learning (GRPO)
**Berkas Target:** `GRPO_submission_PGABL_MuhammadIkhlasulAmalAkbar.ipynb`

Tahap ini bertujuan meningkatkan kemampuan penalaran (*reasoning*) model hukum Anda menggunakan metode **Group Relative Policy Optimization (GRPO)** (fitur Skilled/Advanced).

### Langkah Kerja:
1. **Restart Runtime / Sesi Colab:**
   * > [!TIP]
     > Sebelum memulai notebook GRPO, sangat disarankan me-restart sesi agar memori VRAM GPU dari notebook SFT sebelumnya bersih dan tidak menyebabkan *Out of Memory* (OOM).
2. **Persiapkan Dataset & Fungsi Reward:**
   * Load dataset dan pastikan format target mendukung proses penalaran dengan tag spesial `<think> ... </think>`.
   * Verifikasi implementasi fungsi kustom `reasoning_length_reward`: fungsi ini memberikan poin proporsional berdasarkan panjang teks di dalam tag `<think>` dan memberi penalti jika model hanya menghasilkan tag kosong.
3. **Jalankan Pelatihan GRPO:**
   * Eksekusi `GRPOTrainer` dengan logging WandB aktif. Monitor perkembangan *reward score* yang semakin naik seiring iterasi training.
4. **Unggah Model GRPO ke Hugging Face Hub:**
   * Setelah training selesai, jalankan perintah `push_to_hub` untuk mengunggah model hasil GRPO ke repositori Anda, misalnya: `AmalAkbar/qwen2.5-3b-indonesian-legal-grpo`.

---

## 📍 Tahap 3: Implementasi Sistem RAG (Retrieval-Augmented Generation)
**Berkas Target:** `RAG_submission_PGABL_MuhammadIkhlasulAmalAkbar.ipynb`

Pada tahap ini, Anda menggabungkan model bahasa hukum yang telah dilatih dengan basis pengetahuan (*knowledge base*) regulasi pemerintah RI yang aktual agar tidak terjadi *halusinasi*.

### Langkah Kerja:
1. **Persiapan Dokumen Hukum (Knowledge Base):**
   * Pastikan folder `Knowledge RAG/` di dalam lingkungan kerja mengandung tepat 4 berkas hukum berikut:
     - `PP Nomor 5 Tahun 2021.pdf`
     - `PP Nomor 35 Tahun 2021.pdf`
     - `PP Nomor 51 Tahun 2023.pdf`
     - `UU Nomor 6 Tahun 2023.pdf`
   * ⚠️ **Peringatan Aturan:** Jangan menambah atau mengurangi daftar file di atas karena akan menyebabkan diskualifikasi (Aturan Poin 5).
2. **Ekstrak Teks & Pembentukan Vector Database:**
   * Jalankan sel pembagian teks (*chunking*) menggunakan `RecursiveCharacterTextSplitter`.
   * Ubah teks menjadi vektor embedding menggunakan model embedding (misal via `HuggingFaceEmbeddings`) dan simpan ke dalam Vector Database lokal (`ChromaDB` atau `FAISS`).
3. **Integrasi Model & Uji Tanya Jawab Hukum (Inference):**
   * Muat model hasil fine-tuning/GRPO Anda dari Hugging Face Hub (`AmalAkbar/qwen2.5-3b-indonesian-legal-grpo`).
   * Bangun *RAG Chain* (retriever + LLM) dan lakukan pengujian pada beberapa skenario kasus hukum nyata (misalnya: perhitungan pesangon lembur menurut PP 35/2021).
   * Pastikan jawaban model menampilkan proses penalaran `<think>...</think>` serta merujuk pada pasal/ayat dokumen PDF yang diekstrak oleh RAG.

---

## 📍 Tahap 4: Update Tautan Model & Visibilitas Publik
**Berkas Target:** `link_huggingface.txt` & Dasbor Hugging Face

Setelah kedua model (SFT & GRPO) berhasil diunggah ke Hugging Face:
1. Buka berkas `link_huggingface.txt` di direktori proyek.
2. Pastikan isi berkas tersebut mencantumkan URL lengkap repositori Anda, contoh:
   ```text
   Model Fine-tuning (SFT): https://huggingface.co/AmalAkbar/qwen2.5-3b-indonesian-legal-sft
   Model GRPO: https://huggingface.co/AmalAkbar/qwen2.5-3b-indonesian-legal-grpo
   ```
3. > [!IMPORTANT]
   > **Verifikasi Visibilitas:** Buka halaman masing-masing model di situs Hugging Face -> tab **Settings** -> pastikan visibilitasnya adalah **Public** (bukan *Private*). Jika *Private*, reviewer tidak bisa menguji dan tugas Anda akan ditolak.

---

## 📍 Tahap 5: Audit & Pemeriksaan Output Notebook
Sebelum mengunduh atau menyalin berkas `.ipynb` ke direktori lokal proyek untuk dikirim, lakukan pemeriksaan kualitas berikut:
* **Output Terekam Lengkap:** Buka kembali ketiga berkas notebook Anda. Pastikan **seluruh output dari eksekusi kode (log training, tabel loss, output print dataset, balasan chatbot RAG) sudah muncul dan tersimpan**.
* ⚠️ **Aturan Poin 3:** Notebook yang dikumpulkan dalam keadaan *kosong* tanpa output eksekusi (karena belum dijalankan atau di-clear output) akan langsung ditolak oleh reviewer.
* Jika Anda mengerjakan di Google Colab, unduh berkas `.ipynb` terbaru via `File -> Download -> Download .ipynb`, lalu timpa (*replace*) berkas lama di direktori lokal komputer Anda (`c:\laragon\www\PGABL`).

---

## 📍 Tahap 6: Pemaketan Berkas (Packaging) & Submission
**Berkas Target:** `package_submission.py` & Terminal Lokal

Langkah terakhir adalah mengemas seluruh berkas proyek menjadi 1 file `.zip` berstandar resmi Dicoding.

### Langkah Kerja:
1. Buka terminal/command prompt di komputer Anda pada folder proyek:
   ```bash
   cd c:\laragon\www\PGABL
   ```
2. Jalankan script autograde pemaket submission:
   ```bash
   python package_submission.py
   ```
3. Script akan memvalidasi keberadaan berkas-berkas berikut:
   - `Fine-tuning_submission_PGABL_MuhammadIkhlasulAmalAkbar.ipynb`
   - `GRPO_submission_PGABL_MuhammadIkhlasulAmalAkbar.ipynb`
   - `RAG_submission_PGABL_MuhammadIkhlasulAmalAkbar.ipynb`
   - `link_huggingface.txt`
   - `requirements.txt`
   - Folder `Knowledge RAG/` beserta isi 4 PDF hukum
4. Jika sukses, terminal akan menampilkan pesan:
   `✅ Success! Submission file PGABL_MuhammadIkhlasulAmalAkbar.zip is ready.`
5. Buka platform Dicoding academy, masuk ke halaman pengumpulan tugas proyek akhir, lalu unggah berkas **`PGABL_MuhammadIkhlasulAmalAkbar.zip`** tersebut.
6. Selamat! Proyek Anda sudah selesai dan siap dinilai! 🎉
