# Lightweight Advanced Vigenère implementation and utilities used by the demos below.
# This provides the classes/methods referenced by the demo functions so the module
# can run without NameError; it's a compact, readable implementation intended for
# demonstration and testing (not optimized for cryptanalysis performance).

import random
import math
from collections import Counter, defaultdict

class AdvancedVigenereCipher:
    def __init__(self, key: str, alphabet: str = None):
        if alphabet is None:
            self.alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        else:
            self.alphabet = alphabet
        # Store uppercase key filtered by alphabet
        self.key = "".join([c for c in key.upper() if c in self.alphabet])
        # Precompute key indices for speed (empty key allowed but handled)
        self._update_key_indices()

    def _update_key_indices(self):
        self.key_indices = [self.alphabet.index(c) for c in self.key] if self.key else []

    def set_key(self, new_key: str):
        self.key = "".join([c for c in new_key.upper() if c in self.alphabet])
        self._update_key_indices()

    def encrypt(self, plaintext: str, preserve_case: bool = False, remove_non_alpha: bool = False) -> str:
        if not self.key_indices:
            return plaintext
        out = []
        key_len = len(self.key_indices)
        ki = 0
        for ch in plaintext:
            ch_up = ch.upper()
            if ch_up in self.alphabet:
                a_idx = self.alphabet.index(ch_up)
                k = self.key_indices[ki % key_len]
                enc = self.alphabet[(a_idx + k) % len(self.alphabet)]
                if preserve_case and ch.islower():
                    enc = enc.lower()
                out.append(enc)
                ki += 1
            else:
                if remove_non_alpha:
                    continue
                out.append(ch)
        return "".join(out)

    def decrypt(self, ciphertext: str, preserve_case: bool = False, remove_non_alpha: bool = False) -> str:
        if not self.key_indices:
            return ciphertext
        out = []
        key_len = len(self.key_indices)
        ki = 0
        for ch in ciphertext:
            ch_up = ch.upper()
            if ch_up in self.alphabet:
                c_idx = self.alphabet.index(ch_up)
                k = self.key_indices[ki % key_len]
                dec = self.alphabet[(c_idx - k) % len(self.alphabet)]
                if preserve_case and ch.islower():
                    dec = dec.lower()
                out.append(dec)
                ki += 1
            else:
                if remove_non_alpha:
                    continue
                out.append(ch)
        return "".join(out)

    def analyze_frequency(self, text: str) -> dict:
        # Count only characters in the alphabet (case-insensitive)
        counts = Counter(c.upper() for c in text if c.upper() in self.alphabet)
        total = sum(counts.values())
        if total == 0:
            return {c: 0.0 for c in self.alphabet}
        return {c: (counts.get(c, 0) / total) * 100.0 for c in self.alphabet}

    def generate_vigenere_table(self) -> str:
        # Generate a textual Vigenère table for the current alphabet
        lines = []
        for i, c in enumerate(self.alphabet):
            shifted = self.alphabet[i:] + self.alphabet[:i]
            lines.append(f"{c} | {' '.join(shifted)}")
        return "\n".join(lines)


class VigenereUtils:
    @staticmethod
    def calculate_ic(text: str) -> float:
        # Index of Coincidence for alphabetic characters (A-Z)
        seq = [c.upper() for c in text if c.isalpha()]
        N = len(seq)
        if N <= 1:
            return 0.0
        counts = Counter(seq)
        numerator = sum(v * (v - 1) for v in counts.values())
        denominator = N * (N - 1)
        return numerator / denominator

    @staticmethod
    def _divisors(n: int, max_div: int = 40):
        divs = set()
        for d in range(2, min(max_div, n) + 1):
            if n % d == 0:
                divs.add(d)
        return divs

    @staticmethod
    def kasiski_examination(text: str) -> dict:
        # Very simple Kasiski-style heuristic:
        # find repeated substrings of length 3..5, record distances and count divisors.
        sanitized = "".join(c.upper() for c in text if c.isalnum())
        seq_lens = (3, 4, 5)
        distances = []
        positions = defaultdict(list)
        for L in seq_lens:
            for i in range(len(sanitized) - L + 1):
                sub = sanitized[i:i+L]
                positions[sub].append(i)
        factor_counts = Counter()
        for sub, pos_list in positions.items():
            if len(pos_list) > 1:
                for i in range(1, len(pos_list)):
                    dist = pos_list[i] - pos_list[i-1]
                    for d in VigenereUtils._divisors(dist, max_div=40):
                        factor_counts[d] += 1
        return dict(factor_counts)

    @staticmethod
    def generate_random_key(length: int) -> str:
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        return "".join(random.choice(alphabet) for _ in range(max(0, int(length))))

    @staticmethod
    def validate_key(key: str) -> bool:
        if not key:
            return False
        return all(c.upper() in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" for c in key)

def demo_advanced_features():
    """Demonstrasi fitur-fitur advanced"""
    print("=== VIGENÈRE CIPHER - IMPLEMENTASI LENGKAP ===\n")
    
    # 1. Basic Usage
    print("1. BASIC USAGE")
    cipher = AdvancedVigenereCipher("SECRET")
    plaintext = "Hello World! Programming is fun."
    
    encrypted = cipher.encrypt(plaintext)
    decrypted = cipher.decrypt(encrypted)
    
    print(f"Plaintext:  {plaintext}")
    print(f"Encrypted:  {encrypted}")
    print(f"Decrypted:  {decrypted}")
    print()
    
    # 2. Case Preservation
    print("2. CASE PRESERVATION")
    encrypted_preserve = cipher.encrypt(plaintext, preserve_case=True)
    decrypted_preserve = cipher.decrypt(encrypted_preserve, preserve_case=True)
    
    print(f"Original:   {plaintext}")
    print(f"Encrypted:  {encrypted_preserve}")
    print(f"Decrypted:  {decrypted_preserve}")
    print()
    
    # 3. Remove Non-Alpha Characters
    print("3. REMOVE NON-ALPHA CHARACTERS")
    encrypted_clean = cipher.encrypt(plaintext, remove_non_alpha=True)
    decrypted_clean = cipher.decrypt(encrypted_clean, remove_non_alpha=True)
    
    print(f"Original:   {plaintext}")
    print(f"Encrypted:  {encrypted_clean}")
    print(f"Decrypted:  {decrypted_clean}")
    print()
    
    # 4. Custom Alphabet
    print("4. CUSTOM ALPHABET")
    custom_cipher = AdvancedVigenereCipher("KEY", "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")
    text_with_digits = "SECRET123"
    encrypted_custom = custom_cipher.encrypt(text_with_digits)
    decrypted_custom = custom_cipher.decrypt(encrypted_custom)
    
    print(f"Original:   {text_with_digits}")
    print(f"Encrypted:  {encrypted_custom}")
    print(f"Decrypted:  {decrypted_custom}")
    print()
    
    # 5. Frequency Analysis
    print("5. FREQUENCY ANALYSIS")
    long_text = "THIS IS A LONGER TEXT FOR FREQUENCY ANALYSIS EXAMPLE"
    encrypted_long = cipher.encrypt(long_text, remove_non_alpha=True)
    
    original_freq = cipher.analyze_frequency(long_text)
    encrypted_freq = cipher.analyze_frequency(encrypted_long)
    
    print("Original Frequency (Top 5):")
    for char, freq in sorted(original_freq.items(), key=lambda x: x[1], reverse=True)[:5]:
        print(f"  {char}: {freq:.2f}%")
    
    print("Encrypted Frequency (Top 5):")
    for char, freq in sorted(encrypted_freq.items(), key=lambda x: x[1], reverse=True)[:5]:
        print(f"  {char}: {freq:.2f}%")
    print()
    
    # 6. Vigenère Table
    print("6. VIGENÈRE TABLE (Partial)")
    small_cipher = AdvancedVigenereCipher("KEY", "ABCDEF")
    table = small_cipher.generate_vigenere_table()
    print(table)
    
    # 7. Cryptanalysis Tools
    print("7. CRYPTANALYSIS TOOLS")
    test_ciphertext = encrypted_long
    ic = VigenereUtils.calculate_ic(test_ciphertext)
    possible_keys = VigenereUtils.kasiski_examination(test_ciphertext)
    
    print(f"Index of Coincidence: {ic:.4f}")
    print("Possible key lengths (Kasiski):")
    for length, count in sorted(possible_keys.items(), key=lambda x: x[1], reverse=True)[:3]:
        print(f"  Length {length}: {count} occurrences")
    print()
    
    # 8. Random Key Generation
    print("8. RANDOM KEY GENERATION")
    random_key = VigenereUtils.generate_random_key(15)
    print(f"Random Key: {random_key}")
    
    # Validasi kunci
    is_valid = VigenereUtils.validate_key(random_key)
    print(f"Key Valid: {is_valid}")

def bahasa_indonesia_example():
    """Contoh dengan teks Bahasa Indonesia"""
    print("\n=== CONTOH BAHASA INDONESIA ===")
    
    cipher = AdvancedVigenereCipher("RAHASIA")
    teks = "Belajar kriptografi sangat menyenangkan dan bermanfaat untuk keamanan data."
    
    terenkripsi = cipher.encrypt(teks, preserve_case=True)
    terdekripsi = cipher.decrypt(terenkripsi, preserve_case=True)
    
    print(f"Teks Asli:      {teks}")
    print(f"Terenkripsi:    {terenkripsi}")
    print(f"Terdekripsi:    {terdekripsi}")
    
    # Analisis frekuensi
    print("\nAnalisis Frekuensi:")
    frekuensi = cipher.analyze_frequency(teks)
    for huruf, persen in sorted(frekuensi.items(), key=lambda x: x[1], reverse=True)[:8]:
        print(f"  {huruf}: {persen:.1f}%")

def file_encryption_example():
    """Contoh enkripsi file teks"""
    import os
    
    print("\n=== FILE ENCRYPTION EXAMPLE ===")
    
    def encrypt_file(input_file: str, output_file: str, key: str):
        """Enkripsi file teks"""
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            cipher = AdvancedVigenereCipher(key)
            encrypted_content = cipher.encrypt(content, preserve_case=True)
            
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(encrypted_content)
            
            print(f"File '{input_file}' berhasil dienkripsi ke '{output_file}'")
            
        except FileNotFoundError:
            print("File tidak ditemukan!")
        except Exception as e:
            print(f"Error: {e}")
    
    def decrypt_file(input_file: str, output_file: str, key: str):
        """Dekripsi file teks"""
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            cipher = AdvancedVigenereCipher(key)
            decrypted_content = cipher.decrypt(content, preserve_case=True)
            
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(decrypted_content)
            
            print(f"File '{input_file}' berhasil didekripsi ke '{output_file}'")
            
        except FileNotFoundError:
            print("File tidak ditemukan!")
        except Exception as e:
            print(f"Error: {e}")
    
    # Contoh penggunaan
    test_content = "Ini adalah contoh teks untuk enkripsi file.\nBaris kedua dari file teks."
    
    # Buat file test
    with open('test_input.txt', 'w', encoding='utf-8') as f:
        f.write(test_content)
    
    # Enkripsi file
    encrypt_file('test_input.txt', 'test_encrypted.txt', 'FILEKEY')
    
    # Dekripsi file
    decrypt_file('test_encrypted.txt', 'test_decrypted.txt', 'FILEKEY')
    
    # Baca dan tampilkan hasil
    with open('test_decrypted.txt', 'r', encoding='utf-8') as f:
        decrypted_content = f.read()
    
    print(f"Hasil dekripsi: {decrypted_content}")
    
    # Bersihkan file test
    for file in ['test_input.txt', 'test_encrypted.txt', 'test_decrypted.txt']:
        if os.path.exists(file):
            os.remove(file)

if __name__ == "__main__":
    demo_advanced_features()
    bahasa_indonesia_example()
    file_encryption_example()