import re
import string
from collections import Counter, defaultdict
from datetime import datetime

class TextProcessor:
    
    # Daftar stopwords Bahasa Indonesia (sederhana)
    INDONESIAN_STOPWORDS = {
        'dan', 'di', 'ke', 'dari', 'yang', 'untuk', 'pada', 'dengan', 'adalah', 'atau',
        'tidak', 'ini', 'itu', 'dalam', 'akan', 'ada', 'kita', 'bisa', 'dapat', 'saya',
        'kamu', 'mereka', 'kita', 'dia', 'kalian', 'kami', 'saja', 'lebih', 'telah',
        'sudah', 'juga', 'jika', 'karena', 'seperti', 'agar', 'bahwa', 'namun', 'oleh',
        'sangat', 'sekali', 'lalu', 'maka', 'setelah', 'sebelum', 'ketika', 'dimana',
        'bagaimana', 'mengapa', 'apa', 'siapa', 'kapan', 'berapa', 'berapa', 'wahai',
        'hai', 'hei', 'oh', 'ya', 'tidak', 'bukan', 'jangan', 'silahkan', 'tolong',
        'maaf', 'terima kasih', 'ya', 'tidak', 'boleh', 'harus', 'perlu', 'bisa'
    }
    
    # class untuk memproses dan menganalisis teks 
    def __init__(self):
        self.text = ""
        self.tokens = []
        self.cleaned_tokens = []
        
    def set_text(self, text):
        # menyimpan teks untuk di proses
        self.text = text.strip()
        return self
        
    def clean_text(self, text=None):
        # membersikan teks dari karakter yang tidak perlu 
        if text is None:
            text = self.text
            
        # 1. ubah ke lowercase
        cleaned = text.lower()
        
        # 2. Hapus angka
        cleaned = re.sub(r'\d+', '', cleaned)
        
        # 3. hapus tanda baca 
        cleaned = cleaned.translate(str.maketrans('','',string.punctuation))
        
        # 4. hapus whitespace berlebih
        cleaned = re.sub(r'\s+', ' ', cleaned).strip()
        
        return cleaned
        
    
    def tokenize(self,text=None):
        # Memecah teks menjadi token
        if text is None: 
            text = self.clean_text()
        
        self.tokens = text.split()
        return self.tokens
    
    def remove_stopwords(sefl, tokens= None):
        # menghapus stopwords
        if tokens is None:
            tokens = self.tokens 
        return []
    
    def calculate_word_frequency(self, tokens):
        """Menghitung frekuensi kata"""
        return {}
    
    def get_statistics(self, text):
        # mendapatkan static teks
        return {
            "word_count" : 0,
            "char_count" : 0,
            "sentence_count" : 0
        }
            