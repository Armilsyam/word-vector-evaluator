##Antarmuka Evaluasi Word Vector GloVe/FastText

# word-vector-evaluator

Berikut adalah panduan lengkap dari saya untuk menstrukturkan dan mendorong (push) proyek ini ke GitHub Anda.

📁 1. Persiapan Struktur Direktori
Buat sebuah folder khusus untuk proyek ini di komputer Anda, lalu buat tiga file utama ini di dalamnya:

Plaintext
word-vector-evaluator/
├── app.py              # (Kode antarmuka Streamlit dari sebelumnya)
├── requirements.txt    # (Daftar dependensi/library)
└── .gitignore          # (File untuk mengecualikan data besar)
Isi requirements.txt:
Ini penting agar GitHub (dan platform hosting nantinya) tahu library apa yang harus diinstal.

Plaintext
streamlit==1.31.0
pandas==2.2.0
numpy==1.26.4
gensim==4.3.2
Isi .gitignore:
Ini akan mencegah Git melacak lingkungan virtual Python dan file model Word Vector yang sangat besar.

Plaintext
# Virtual environment
venv/
env/
__pycache__/

# Model files & Datasets
*.bin
*.vec
*.model
*.npy
*.txt
!requirements.txt
💻 2. Inisialisasi dan Push ke GitHub (via Terminal)
Buka terminal atau Command Prompt Anda, arahkan ke folder word-vector-evaluator, dan jalankan perintah berikut secara berurutan:

Bash
# 1. Inisialisasi repositori Git lokal
git init

# 2. Tambahkan semua file yang tidak dikecualikan di .gitignore
git add .

# 3. Buat commit pertama Anda
git commit -m "feat: inisialisasi antarmuka word vector evaluasi"

# 4. Ubah nama branch utama menjadi 'main' (standar GitHub)
git branch -M main

# 5. Hubungkan ke repositori GitHub kosong yang sudah Anda buat (GANTI URL DI BAWAH)
git remote add origin https://github.com/username-anda/nama-repo-anda.git

# 6. Push kode ke GitHub
git push -u origin main
🚀 Langkah Selanjutnya: Pipeline Deployment
Begitu proyek ini mendarat dengan aman di GitHub, arsitektur Anda sudah siap untuk tahap selanjutnya. Repositori ini dapat langsung ditarik (pull) secara otomatis menggunakan fitur CI/CD.

Jika ke depannya antarmuka ini akan dikembangkan menjadi sebuah API (microservice) untuk mendukung fitur pencarian di Kamus Besar Digital, Anda bisa dengan mudah menyambungkan branch utama repositori ini langsung ke platform deployment andalan untuk di-Render, atau memisahkan frontend untuk di-deploy ke Vercel atau Netlify.
