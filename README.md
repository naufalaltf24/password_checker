# 🔐 Password Checker  

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)  

---

## 🧠 Overview  

**Password Checker** adalah proyek kecil yang saya kerjakan di **JupyterLab (Anaconda)** untuk melatih logika dasar pemrograman Python.  
Tujuan utama program ini adalah untuk membantu pengguna mengecek seberapa kuat password yang mereka buat — apakah tergolong **lemah**, **sedang**, atau **kuat**.  

Walaupun sederhana, proyek ini sangat berguna untuk memahami konsep dasar Python seperti:
- **Fungsi (function)** dan parameter,  
- **Kondisional (if–else)** dan **looping**,  
- serta **error handling** untuk menangani input yang tidak valid.  

---

## 🧩 Komponen yang Digunakan  

- **Function** → `password_checker()` untuk mengecek kekuatan password.  
- **Docstring** → menjelaskan parameter dan nilai kembalian fungsi.  
- **Conditional Statement & Iteration** → digunakan untuk memeriksa kriteria password (huruf besar, kecil, angka, simbol).  
- **Exception Handling** → memastikan program tetap berjalan walau input tidak sesuai tipe data.  

---

## ⚙️ Cara Kerja Program  

1. Pengguna memberikan input berupa password (`string`).  
2. Program akan mengecek apakah password memenuhi beberapa kriteria:
   - Minimal **8 karakter**.  
   - Mengandung **huruf besar**.  
   - Mengandung **huruf kecil**.  
   - Mengandung **angka**.  
   - Mengandung **simbol spesial**.  
3. Berdasarkan hasil pengecekan, program akan memberikan kategori:
   - 🟥 **Weak** → hanya memenuhi ≤2 kriteria.  
   - 🟨 **Medium** → memenuhi 3–4 kriteria.  
   - 🟩 **Strong** → memenuhi semua kriteria.  

---

## 🧠 Contoh Penggunaan  

```python
import module

print(module.password_checker("naufal"))
print(module.password_checker("naufal09"))
print(module.password_checker("@Naufal1234"))
```

Output:
```python
Weak
Medium
Strong
```

## 📁 Struktur Folder
PASSWORD-CHECKER/<br>
├── module.py # berisi definisi fungsi password_checker()<br>
└── Password-Checker.ipynb # notebook utama yang dijalankan di JupyterLab (Anaconda)<br>
└── README.md

## 🚨 Error Handling

Jika input bukan string, fungsi akan menampilkan error berikut:
```
TypeError: Password harus berupa string!
```


## 👨‍💻 Author
Naufal Althaf Reswara <br>
🧑‍🎓 Information Systems Student — Universitas Brawijaya<br>
📅 Created: October 2025<br>
🧾 Project Type: Mini Python Project (JupyterLab — Anaconda)
