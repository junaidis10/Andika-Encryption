# Vigenere Cipher

Aplikasi edukasi Vigenere Cipher berbasis Streamlit.

## Menjalankan secara lokal

```bash
pip install -r requirements.txt
streamlit run Vigenere_App.py
```

## Deploy agar dapat diakses online

1. Unggah `Vigenere_App.py`, `Sub_Vigenere.py`, dan `requirements.txt` ke repository GitHub.
2. Buka [share.streamlit.io](https://share.streamlit.io/) dan masuk menggunakan akun GitHub.
3. Pilih **Create app**, lalu pilih repository dan branch yang berisi aplikasi.
4. Isi **Main file path** dengan `streamlit_app.py`, kemudian pilih **Deploy**.
5. Setelah proses deploy selesai, gunakan URL yang diberikan Streamlit untuk mengakses aplikasi secara online.

Repository private juga dapat digunakan jika Streamlit Community Cloud telah diberi izin untuk mengaksesnya. Setiap perubahan yang di-push ke branch terpilih akan memicu deploy ulang.

## Jika deploy ditolak

- Pesan **“This file does not exist”**: pastikan `streamlit_app.py` dan `Vigenere_App.py` sudah di-push ke branch GitHub yang dipilih.
- Pesan **“You can only have one private app per workspace”**: workspace sudah memakai slot aplikasi privat. Pilih opsi untuk menjadikan aplikasi publik, atau hapus aplikasi privat lain di workspace sebelum mencoba deploy lagi.
