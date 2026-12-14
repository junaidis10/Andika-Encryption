import streamlit as st
import pandas as pd
from Sub_Vigenere import AdvancedVigenereCipher

# Konfigurasi halaman
st.set_page_config(
    page_title="Vigenere Cipher - Penjelasan & Perhitungan",
    page_icon="🔐",
    layout="wide"
)

# CSS Custom
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #ff7f0e;
        font-weight: bold;
        margin-top: 1.5rem;
        margin-bottom: 0.5rem;
    }
    .info-box {
        background-color: #e7f3ff;
        color: #004085;
        padding: 1rem;
        border-radius: 5px;
        border-left: 5px solid #1f77b4;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        border-left: 5px solid #28a745;
        margin: 1rem 0;
    }
    .calculation-step {
        background-color: #fff3cd;
        color: #856404;
        padding: 0.8rem;
        border-radius: 5px;
        margin: 0.5rem 0;
        font-family: 'Courier New', monospace;
    }
    .formula-box {
        background-color: #f8f9fa;
        color: #495057;
        padding: 1rem;
        border-radius: 5px;
        border: 2px dashed #6c757d;
        margin: 1rem 0;
        font-family: 'Courier New', monospace;
        font-size: 1.1rem;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="main-header">🔐 ENKRIPSI VIGENERE CIPHER</p>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; font-size: 1.2rem;">Penjelasan Lengkap & Perhitungan Detail</p>', unsafe_allow_html=True)

# Fungsi helper
def get_char_index(char):
    """Mendapatkan index karakter (A=0, B=1, ..., Z=25)"""
    return ord(char) - ord('A')

def get_char_from_index(index):
    """Mendapatkan karakter dari index"""
    return chr((index % 26) + ord('A'))

@st.cache_data
def create_vigenere_table():
    """Membuat tabel Vigenere lengkap"""
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    table = []
    for i in range(26):
        row = [alphabet[(i + j) % 26] for j in range(26)]
        table.append(row)
    return pd.DataFrame(data=table, 
                       columns=pd.Index(list(alphabet)),
                       index=pd.Index(list(alphabet)))

# Sidebar
st.sidebar.title("⚙️ Pengaturan")
st.sidebar.markdown("---")

# Input dinamis
mode = st.sidebar.radio("Mode:", ["🔒 Enkripsi", "🔓 Dekripsi"])
text_label = "Plaintext:" if mode == "🔒 Enkripsi" else "Ciphertext:"
text_placeholder = "Masukkan plaintext" if mode == "🔒 Enkripsi" else "Masukkan ciphertext"
plaintext_input = st.sidebar.text_input(
    text_label,
    value="",
    placeholder=text_placeholder,
    max_chars=5000
).upper()
key_input = st.sidebar.text_input(
    "Key:",
    value="",
    placeholder="Masukkan key",
    max_chars=128
).upper()

# Filter hanya huruf
plaintext = ''.join([c for c in plaintext_input if c.isalpha()])
key = ''.join([c for c in key_input if c.isalpha()])

# Tombol proses
st.sidebar.markdown("---")
process_button = st.sidebar.button(
    f"{'🔒 Enkripsi' if mode == '🔒 Enkripsi' else '🔓 Dekripsi'}", 
    use_container_width=True
)
if process_button:
    st.session_state["process_requested"] = True

# Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📖 Penjelasan", 
    "🔢 Perhitungan Detail", 
    "📊 Tabel Vigenere",
    "📈 Analisis"
])

# TAB 1: PENJELASAN
with tab1:
    st.markdown('<p class="sub-header">📖 Apa itu Vigenere Cipher?</p>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    <b>Vigenere Cipher</b> adalah metode enkripsi polialfabetik yang menggunakan serangkaian 
    Caesar cipher berdasarkan huruf-huruf dari sebuah kata kunci (key). Metode ini lebih aman 
    dibandingkan Caesar cipher karena menggunakan substitusi yang berbeda untuk setiap huruf.
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🔒 Rumus Enkripsi")
        st.markdown("""
        <div class="formula-box">
        C<sub>i</sub> = (P<sub>i</sub> + K<sub>i</sub>) mod 26
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        **Keterangan:**
        - C<sub>i</sub> = Karakter ciphertext ke-i
        - P<sub>i</sub> = Karakter plaintext ke-i
        - K<sub>i</sub> = Karakter key ke-i (diulang jika perlu)
        - mod 26 = Sisa pembagian dengan 26 (jumlah huruf alfabet)
        """)
    
    with col2:
        st.markdown("### 🔓 Rumus Dekripsi")
        st.markdown("""
        <div class="formula-box">
        P<sub>i</sub> = (C<sub>i</sub> - K<sub>i</sub>) mod 26
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        **Keterangan:**
        - P<sub>i</sub> = Karakter plaintext ke-i
        - C<sub>i</sub> = Karakter ciphertext ke-i
        - K<sub>i</sub> = Karakter key ke-i (diulang jika perlu)
        - mod 26 = Sisa pembagian dengan 26
        """)
    
    st.markdown("### 📝 Langkah-langkah Enkripsi")
    st.markdown("""
    1. **Persiapan Key**: Ulangi key hingga panjangnya sama dengan plaintext
    2. **Konversi ke Angka**: Ubah setiap huruf menjadi angka (A=0, B=1, ..., Z=25)
    3. **Penjumlahan**: Tambahkan nilai plaintext dengan nilai key
    4. **Modulo 26**: Ambil sisa hasil bagi dengan 26
    5. **Konversi Kembali**: Ubah angka hasil menjadi huruf
    """)

# TAB 2: PERHITUNGAN DETAIL
with tab2:
    if plaintext and key and st.session_state.get("process_requested", False):
        st.markdown('<p class="sub-header">🔢 Perhitungan Detail</p>', unsafe_allow_html=True)
        
        # Inisialisasi cipher
        cipher = AdvancedVigenereCipher(key)
        
        # Ulangi key sesuai panjang plaintext
        repeated_key = (key * ((len(plaintext) // len(key)) + 1))[:len(plaintext)]
        
        # Tampilkan input
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""
            <div class="info-box">
            <b>{'Plaintext' if mode == '🔒 Enkripsi' else 'Ciphertext'}:</b><br>
            <span style="font-size: 1.5rem; font-family: monospace;">{plaintext}</span>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="info-box">
            <b>Key (diulang):</b><br>
            <span style="font-size: 1.5rem; font-family: monospace;">{repeated_key}</span>
            </div>
            """, unsafe_allow_html=True)
        
        # Proses enkripsi/dekripsi
        if mode == "🔒 Enkripsi":
            result = cipher.encrypt(plaintext, remove_non_alpha=True)
            operation_symbol = "+"
            formula_text = "Enkripsi"
        else:
            result = cipher.decrypt(plaintext, remove_non_alpha=True)
            operation_symbol = "-"
            formula_text = "Dekripsi"
        
        with col3:
            st.markdown(f"""
            <div class="success-box">
            <b>{'Ciphertext' if mode == '🔒 Enkripsi' else 'Plaintext'}:</b><br>
            <span style="font-size: 1.5rem; font-family: monospace; color: #28a745;">{result}</span>
            </div>
            """, unsafe_allow_html=True)
        
        # Tabel perhitungan detail
        st.markdown(f"### 📊 Tabel Perhitungan {formula_text}")
        
        calculation_data = []
        for i in range(len(plaintext)):
            p_char = plaintext[i]
            k_char = repeated_key[i]
            r_char = result[i]
            
            p_val = get_char_index(p_char)
            k_val = get_char_index(k_char)
            r_val = get_char_index(r_char)
            
            if mode == "🔒 Enkripsi":
                formula = f"({p_val} + {k_val}) mod 26 = {r_val}"
            else:
                formula = f"({p_val} - {k_val}) mod 26 = {r_val}"
            
            calculation_data.append({
                "No": i + 1,
                f"{'P' if mode == '🔒 Enkripsi' else 'C'}": p_char,
                f"{'P' if mode == '🔒 Enkripsi' else 'C'} (nilai)": p_val,
                "K": k_char,
                "K (nilai)": k_val,
                "Perhitungan": formula,
                f"{'C' if mode == '🔒 Enkripsi' else 'P'} (nilai)": r_val,
                f"{'C' if mode == '🔒 Enkripsi' else 'P'}": r_char
            })
        
        df_calculation = pd.DataFrame(calculation_data)
        st.dataframe(df_calculation, use_container_width=True, height=400)
        
        # Perhitungan step-by-step untuk beberapa karakter pertama
        st.markdown("### 🔍 Contoh Perhitungan Step-by-Step (3 karakter pertama)")
        
        for i in range(min(3, len(plaintext))):
            p_char = plaintext[i]
            k_char = repeated_key[i]
            r_char = result[i]
            
            p_val = get_char_index(p_char)
            k_val = get_char_index(k_char)
            r_val = get_char_index(r_char)
            
            st.markdown(f"""
            <div class="calculation-step">
            <b>Karakter ke-{i+1}:</b><br>
            • {'Plaintext' if mode == '🔒 Enkripsi' else 'Ciphertext'}: {p_char} = {p_val}<br>
            • Key: {k_char} = {k_val}<br>
            • Perhitungan: {p_val} {operation_symbol} {k_val} = {p_val + k_val if mode == '🔒 Enkripsi' else p_val - k_val}<br>
            • Modulo 26: {p_val + k_val if mode == '🔒 Enkripsi' else p_val - k_val} mod 26 = {r_val}<br>
            • <b>Hasil: {r_val} = {r_char}</b>
            </div>
            """, unsafe_allow_html=True)

# TAB 3: TABEL VIGENERE
with tab3:
    st.markdown('<p class="sub-header">📊 Tabel Vigenere Lengkap</p>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    Tabel di bawah ini menunjukkan seluruh kemungkinan hasil enkripsi Vigenere Cipher.
    Baris menunjukkan karakter <b>key</b>, kolom menunjukkan karakter <b>plaintext</b>,
    dan sel pertemuan menunjukkan karakter <b>ciphertext</b> yang dihasilkan.
    </div>
    """, unsafe_allow_html=True)
    
    vigenere_table = create_vigenere_table()
    
    # Highlight key dan plaintext jika ada
    if plaintext and key:
        st.markdown(f"**Key yang digunakan:** `{key}`")
        st.markdown(f"**Plaintext:** `{plaintext}`")
    
    st.dataframe(vigenere_table, use_container_width=True, height=600)
    
    st.markdown("""
    ### 📖 Cara Menggunakan Tabel:
    1. **Untuk Enkripsi**: Pilih baris sesuai huruf key, kolom sesuai huruf plaintext
    2. **Untuk Dekripsi**: Pilih baris sesuai huruf key, cari huruf ciphertext di baris tersebut, 
       kemudian lihat kolom untuk mendapatkan plaintext
    """)

# TAB 4: ANALISIS
with tab4:
    if plaintext and key:
        st.markdown('<p class="sub-header">📈 Analisis Statistik</p>', unsafe_allow_html=True)
        
        cipher = AdvancedVigenereCipher(key)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 📊 Informasi Input")
            st.metric("Panjang Plaintext", len(plaintext))
            st.metric("Panjang Key", len(key))
            st.metric("Key Diulang", (len(plaintext) // len(key)) + (1 if len(plaintext) % len(key) else 0))
        
        with col2:
            st.markdown("### 🔐 Hasil Enkripsi")
            encrypted = cipher.encrypt(plaintext, remove_non_alpha=True)
            st.metric("Panjang Ciphertext", len(encrypted))
            st.code(encrypted, language=None)
        
        # Analisis frekuensi
        st.markdown("### 📊 Analisis Frekuensi Karakter")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Frekuensi Plaintext:**")
            freq_plain = cipher.analyze_frequency(plaintext)
            freq_plain_sorted = {k: v for k, v in sorted(freq_plain.items(), key=lambda x: x[1], reverse=True) if v > 0}
            
            if freq_plain_sorted:
                df_freq_plain = pd.DataFrame([
                    {"Huruf": k, "Frekuensi (%)": f"{v:.2f}"} 
                    for k, v in list(freq_plain_sorted.items())[:10]
                ])
                st.dataframe(df_freq_plain, use_container_width=True, hide_index=True)
        
        with col2:
            st.markdown("**Frekuensi Ciphertext:**")
            freq_cipher = cipher.analyze_frequency(encrypted)
            freq_cipher_sorted = {k: v for k, v in sorted(freq_cipher.items(), key=lambda x: x[1], reverse=True) if v > 0}
            
            if freq_cipher_sorted:
                df_freq_cipher = pd.DataFrame([
                    {"Huruf": k, "Frekuensi (%)": f"{v:.2f}"} 
                    for k, v in list(freq_cipher_sorted.items())[:10]
                ])
                st.dataframe(df_freq_cipher, use_container_width=True, hide_index=True)
        
        # Distribusi karakter
        st.markdown("### 📈 Distribusi Karakter")
        
        from collections import Counter
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Distribusi Plaintext:**")
            plain_counter = Counter(plaintext)
            plain_dist = pd.DataFrame([
                {"Huruf": k, "Jumlah": v} 
                for k, v in plain_counter.most_common()
            ])
            st.bar_chart(plain_dist.set_index("Huruf"))
        
        with col2:
            st.markdown("**Distribusi Ciphertext:**")
            cipher_counter = Counter(encrypted)
            cipher_dist = pd.DataFrame([
                {"Huruf": k, "Jumlah": v} 
                for k, v in cipher_counter.most_common()
            ])
            st.bar_chart(cipher_dist.set_index("Huruf"))

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #6c757d; padding: 1rem;">
    <p><b>Vigenere Cipher Application</b> - Educational Cryptography Tool</p>
    <p>Dibuat oleh Andika Surya Saputra menggunakan Streamlit</p>
</div>
""", unsafe_allow_html=True)
