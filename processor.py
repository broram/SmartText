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
    
    def remove_stopwords(self, tokens= None):
        # menghapus stopwords
        if tokens is None:
            tokens = self.tokens 
        
        self.cleaned_tokens = [ 
            token for token in tokens
            if token not in self.INSONESIAN_STOPWORDS and len(token) > 2
        ]
        return self.cleaned_tokens
    
    def calculate_word_frequency(self, tokens=None):
        """Menghitung frekuensi kata"""
        if tokens is None:
            tokens = self.cleaned_tokens if self.cleaned_tokens else self.tokens
            
        return Counter(tokens)
    
    def get_top_words(self, n=10):
        # mendapatkan n kata teratas berdasarkan frekuensi 
        fred = self.calculate_word_frequency()
        return fred.most_common(n)
    
    def get_statistics(self, text=None):
        # mendapatkan static teks
        if text is None:
            text = self.text
            
        cleaned = self.clean_text(text)
        tokens = self.tokenize(cleaned)
        cleaned_tokens = self.remove_stopwords(tokens)
        word_freq = self.calculate_word_frequency(cleaned_tokens)
        
        # hitung rata rata panjang kata
        if tokens:
            avg_word_len = sum(len(word) for word in tokens) / len(tokens)
        else:
            avg_word_len = 0
            
        # hitung kepadatan kata unik
        if tokens:
            unique_ratio = len(set(tokens)) / len(tokens)
        else:
            unique_ratio = 0
            
        return {
            "original_length": len(text),
            "cleaned_length": len(cleaned),
            "word_count": len(tokens),
            "cleaned_word_count": len(cleaned_tokens),
            "unique_words": len(set(tokens)),
            "unique_cleaned_words": len(set(cleaned_tokens)),
            "sentence_count": len(re.split(r'[.!?]+', text)),
            "avg_word_length": round(avg_word_len, 2),
            "unique_word_ratio": round(unique_ratio, 3),
            "character_count_no_spaces": len(text.replace(" ", "")),
            "top_words": dict(self.get_top_words(5))
        }
    
    def detect_language_simple(self, text=None):
        # deteksi bahasa indonesia berdasarkan kata umum
        if text is None:
            text = self.text.lower()
            
        # Kata umum dalam berbagai bahasa
        indonesian_words = {'dan', 'di', 'ke', 'yang', 'untuk', 'dengan', 'ini', 'itu', 'ada', 'saya'}
        english_words = {'the', 'and', 'to', 'of', 'in', 'is', 'that', 'it', 'for', 'with'}
        
        indo_count = sum(1 for word in text.split() if word in indonesian_words)
        eng_count = sum(1 for word in text.split() if word in english_words)
        
        if indo_count > eng_count:
            return "Indonesia"
        elif eng_count > indo_count:
            return "English"
        else:
            return "Unknown/Tidak dapat dideteksi"
        
    def generate_summary(self, text=None, max_sentences=3):
        # membuat ringkasan sederhana
        if text is None:
            text = self.text
            
        # pisahakan kalimatnya disini 
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        if len(sentences) <= max_sentences:
            return " ".join(sentences)
        
        # ambil kalimat pertama, kedua, dan terakir
        summary = []
        if len(sentences) > 0:
            summary.append(sentences[0])
        if len(sentences) > 1:
            summary.append(sentences[1])
        if len(sentences) > 2:
            summary.append(sentences[-1])
            
        return "... ".join(summary) + " ..."
        
    def analyze_text_comprehensive(self, text):
        # analisis teks secara komprehensif
        self.set_text(text)
        
        stats = self.get_statistics(text)
        stats.update({
            "detected_language": self.detect_language_simple(text),
            "summary": self.generate_summary(text),
            "analysis_timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "has_stopwords": len(self.tokens) != len(self.cleaned_tokens),
            "stopwords_removed": len(self.tokens) - len(self.cleaned_tokens)
        })

        return stats
            