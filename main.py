import customtkinter as ctk
from tkinter import ttk
import tkinter as tk
from processor import TextProcessor
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from datetime import datetime

class MiniAIAssistant:
    def __init__(self):
        # inisalisasi aplikasi utama
        self.root = ctk.CTk()
        self.processor = TextProcessor()
        self.setup_window()
        self.setup_ui()
        self.setup_theme()
        
    def setup_window(self):
        # konfigurasi window utama
        self.root.title("Mini AI Asisistan - SmartText")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
    def setup_theme(self):
        #setup tema aplikasi
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
    def setup_ui(self):
        # setup antar muka pengguna lengkap 
        # main container dengan grid
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        
        # header section
        header_frame = ctk.CTkFrame(self.root, corner_radius=10)
        header_frame.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        header_frame.grid_columnconfigure(0, weight=1)
        
        header_label = ctk.CTkLabel(
            header_frame,
            text="🤖 SmartText - Mini AI Assistant",
            font=("Arial", 26, "bold"),
            text_color="#4CC9F0"
        )
        header_label.grid(row=0, column=0, pady=15)
        
        subtitle = ctk.CTkLabel(
            header_frame,
            text="Analisis teks cerdas dengan AI • Tokenisasi • Sentimen • Klasifikasi",
            font=("Arial", 12),
            text_color="#B0B0B0"
        )
        subtitle.grid(row=1, column=0, pady=(0, 10))
        
        # main content area (2 kolom)
        main_frame = ctk.CTkFrame(self.root)
        main_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        main_frame.grid_rowconfigure(0, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_columnconfigure(1, weight=1)
        
        # kolom kiri = input
        left_frame = ctk.CTkFrame(main_frame)
        left_frame.grid(row=0, column=0, padx=(0, 10), pady=10, sticky="nsew")
        
        # label input
        input_label = ctk.CTkLabel(
            left_frame,
            text="📝 INPUT TEKS",
            font=("Arial", 16, "bold")
        )
        input_label.pack(pady=(15, 5))
        
        # textbox input dengan scrollbar
        self.text_input = ctk.CTkTextbox(
            left_frame,
            height=300,
            font=("Consolas", 12),
            border_width=2,
            border_color="#3A3A3A"
        )
        self.text_input.pack(pady=10, padx=15, fill="both", expand=True)
        self.text_input.insert("1.0", """Contoh teks untuk dianalisis:

Aplikasi AI ini sangat membantu dalam menganalisis dokumen teks. 
Dengan teknologi machine learning, kita dapat memahami sentimen dan 
kategori teks secara otomatis. 

Teknologi berkembang pesat di Indonesia, khususnya dalam bidang 
kecerdasan buatan dan data science. Banyak startup lokal yang 
memanfaatkan AI untuk solusi inovatif.""")
        
        # tombol Acion 
        button_frame = ctk.CTkFrame(left_frame)
        button_frame.pack(pady=10, padx=15, fill="x")
        
        self.analyze_btn = ctk.CTkButton(
            button_frame,
            text="🔍 ANALYZE TEXT",
            command=self.analyze_text,
            font=("Arial", 14, "bold"),
            height=45,
            fg_color="#4361EE",
            hover_color="#3A56D4"
        )
        self.analyze_btn.pack(side="left", padx=(0, 10), expand=True, fill="x")
        
        self.clear_btn = ctk.CTkButton(
            button_frame,
            text="🗑️ CLEAR",
            command=self.clear_text,
            font=("Arial", 14),
            height=45,
            fg_color="#7209B7",
            hover_color="#5A0890"
        )
        self.clear_btn.pack(side="right", expand=True, fill="x")
        
        # quick stats
        stats_frame = ctk.CTkFrame(left_frame)
        stats_frame.pack(pady=(10, 15), padx=15, fill="x")
        
        stats_label = ctk.CTkLabel(
            stats_frame,
            text="📊 STATISTIK CEPAT",
            font=("Arial", 12, "bold")
        )
        stats_label.pack(pady=5)
        
        self.stats_display = ctk.CTkLabel(
            stats_frame,
            text="Klik 'Analyze' untuk melihat statistik",
            font=("Arial", 10),
            text_color="#808080"
        )
        self.stats_display.pack(pady=(0, 10))
        
        # kolom kanan: output
        right_frame = ctk.CTkFrame(main_frame)
        right_frame.grid(row=0, column=1, padx=(10, 0), pady=10, sticky="nsew")
        right_frame.grid_rowconfigure(1, weight=1)
        right_frame.grid_columnconfigure(0, weight=1)
        
        # tap view untuk berbagai output
        self.tabview = ctk.CTkTabview(right_frame)
        self.tabview.pack(pady=10, padx=10, fill="both", expand=True)
        
        # tap 1: statistik
        self.stats_tab = self.tabview.add("📈 STATISTIK")
        self.setup_stats_tab()
        
        # tap 2: analisis
        self.analysis_tab = self.tabview.add("🔍 ANALISIS")
        self.setup_analysis_tab()
        
        # tap 3: kata kunci
        self.keywords_tab = self.tabview.add("🔑 KATA KUNCI")
        self.setup_keywords_tab()
        
        # tap 4: Ringkasan
        self.summary_tab = self.tabview.add("📄 RINGKASAN")
        self.setup_summary_tab()
        
        # footer/status bar
        footer_frame = ctk.CTkFrame(self.root, height=40)
        footer_frame.grid(row=2, column=0, padx=20, pady=(5, 20), sticky="ew")
        footer_frame.grid_columnconfigure(0, weight=1)
        
        self.status_bar = ctk.CTkLabel(
            footer_frame,
            text="✅ Status: Siap. Masukkan teks dan klik 'Analyze'",
            font=("Arial", 11)
        )
        self.status_bar.grid(row=0, column=0, padx=20, pady=10, sticky="w")
        
        self.time_label = ctk.CTkLabel(
            footer_frame,
            text=f"🕐 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            font=("Arial", 11)
        )
        self.time_label.grid(row=0, column=1, padx=20, pady=10, sticky="e")
        
    def setup_stats_tab(self):
        # setup tap statistik
        # container untuk statistik
        container = ctk.CTkScrollableFrame(self.stats_tab)
        container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Label placeholder
        self.stats_content = ctk.CTkLabel(
            container,
            text="Statistik akan muncul di sini",
            font=("Arial", 12),
            justify="left"
        )
        self.stats_content.pack(pady=20)
        
    def setup_analysis_tab(self):
        # setup tap analisis mendalam 
        container = ctk.CTkScrollableFrame(self.analysis_tab)
        container.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.analysis_content = ctk.CTkLabel(
            container,
            text="Analisis mendalam akan muncul di sini",
            font=("Arial", 12),
            justify="left"
        )
        self.analysis_content.pack(pady=20)
        
    def setup_keywords_tab(self):
        # setup tap kata kunci
        container = ctk.CTkScrollableFrame(self.keywords_tab)
        container.pack(fill="both", expand=True, padx=10, pady=10) 
        
        self.keywords_content = ctk.CTkLabel(
            container,
            text="kata kunci akan muncul di sini",
            font=("Arial",12),
            justify="left"
        )
        self.keywords_content.pack(pady=20)
        
    def setup_summary_tab(self):
        #setup tap ringkasan
        container = ctk.CTkScrollableFrame(self.summary_tab)
        container.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.summary_content = ctk.CTkLabel(
            container,
            text="Ringkasan teks akan muncul di sini...",
            font=("Arial", 12),
            justify="left"
        )
        self.summary_content.pack(pady=20)
        
    def analyze_text(self):
        #handler untuk tombol analyze
        text = self.text_input.get("1.0", "end-1c")
        
        if not text.strip():
            self.status_bar.configure(text="❌ Error: Teks kosong!")
            return
            
        try:
            self.status_bar.configure(text="⏳ Status: Memproses teks...")
            self.root.update()
            
            # analisis teks menggunakan TextProcessor
            results = self.processor.analyze_text_comprehensive(text)

            # update statistik cepat
            self.update_quick_stats(results)

            # update tap statistik
            self.update_stats_tab(results)

            # update tap analisis
            self.update_analysis_tab(results)
            
            # update tap kata kunci
            self.update_keywords_tab(results)

            # update tap ringkasan
            self.update_summary_tab(results)
            
            # update tap status dan waktu    
            self.status_bar.configure(text="✅ Status: Analisis selesai!")
            self.time_label.configure(text=f"🕐 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
        except Exception as e:
            self.status_bar.configure(text=f"❌ Error: {str(e)}")   
        
    def update_quick_stats(self, results):
        """Update statistik cepat di panel kiri"""
        stats_text = f"""
        📊 STATISTIK TEKS:
        
        • Jumlah Kata: {results['word_count']}
        • Kata Setelah Pembersihan: {results['cleaned_word_count']}
        • Jumlah Karakter: {results['character_count_no_spaces']}
        • Jumlah Kalimat: {results['sentence_count']}
        • Bahasa Terdeteksi: {results['detected_language']}
        """
        self.stats_display.configure(text=stats_text)
    
    def update_stats_tap(self, results):
        """Update tab statistik lengkap"""
        stats_text = f"""
        📈 STATISTIK TEKS LENGKAP
        
        {'='*50}
        
        📝 INFORMASI DASAR:
        • Panjang teks asli: {results['original_length']} karakter
        • Panjang teks bersih: {results['cleaned_length']} karakter
        • Jumlah karakter (tanpa spasi): {results['character_count_no_spaces']}
        
        📊 STATISTIK KATA:
        • Total kata: {results['word_count']}
        • Kata unik: {results['unique_words']}
        • Kata setelah stopwords removal: {results['cleaned_word_count']}
        • Kata unik setelah cleaning: {results['unique_cleaned_words']}
        • Rasio kata unik: {results['unique_word_ratio'] * 100:.1f}%
        • Rata-rata panjang kata: {results['avg_word_length']} karakter
        
        📑 STATISTIK KALIMAT:
        • Jumlah kalimat: {results['sentence_count']}
        • Rata-rata kata per kalimat: {(results['word_count'] / results['sentence_count']):.1f} (jika ada kalimat)
        
        🌐 INFORMASI LAIN:
        • Bahasa terdeteksi: {results['detected_language']}
        • Stopwords yang dihapus: {results['stopwords_removed']}
        • Timestamp analisis: {results['analysis_timestamp']}
        
        {'='*50}
        """
        self.stats_content.configure(text=stats_text)
        
    def update_analysis_tap(self,results):
        """Update tab analisis mendalam"""
        # Hitung beberapa metrik tambahan
        char_count = results['character_count_no_spaces']
        word_count = results['word_count']
        
        if word_count > 0:
            avg_word_len = char_count / word_count
            reading_time = word_count / 200  # 200 kata per menit
        else:
            avg_word_len = 0
            reading_time = 0
            
        analysis_text = f"""
        🔍 ANALISIS MENDALAM
        
        {'='*50}
        
        📖 KARAKTERISTIK TEKS:
        
        1. KERAPATAN KATA:
           • Kepadatan informasi: {(results['unique_word_ratio'] * 100):.1f}%
           • Rasio kata unik tinggi (>30%) menunjukkan variasi kosa kata yang baik
           • Rasio kata unik rendah (<15%) menunjukkan repetisi
        
        2. KOMPLEKSITAS:
           • Panjang kata rata-rata: {avg_word_len:.1f} karakter
           • Teks dengan rata-rata >5 karakter cenderung lebih formal/teknis
           • Teks dengan rata-rata <4 karakter cenderung informal/sederhana
        
        3. WAKTU BACA:
           • Perkiraan waktu baca: {reading_time:.1f} menit
           • Asumsi: 200 kata per menit
        
        4. KUALITAS TEKS:
           • Stopwords dihapus: {results['stopwords_removed']} kata
           • {("✅ Stopwords minimal - teks padat informasi" if results['stopwords_removed'] < word_count * 0.4 
              else "⚠️ Banyak stopwords - pertimbangkan editing")}
        
        5. STRUKTUR:
           • {f"✅ Struktur baik ({results['sentence_count']} kalimat)" if results['sentence_count'] > 1 
              else "⚠️ Hanya 1 kalimat - pertimbangkan paragraf lebih panjang"}
        
        {'='*50}
        
        💡 REKOMENDASI:
        """
        
        # Rekomendasi berdasarkan analisis
        recommendations = []
        
        if results['word_count'] < 50:
            recommendations.append("• Teks terlalu pendek untuk analisis mendalam")
        elif results['word_count'] > 500:
            recommendations.append("• Teks panjang - pertimbangkan ringkasan")
            
        if results['unique_word_ratio'] < 0.15:
            recommendations.append("• Variasi kata rendah - pertimbangkan sinonim")
        elif results['unique_word_ratio'] > 0.4:
            recommendations.append("• ✅ Variasi kata sangat baik")
            
        if results['stopwords_removed'] > results['word_count'] * 0.5:
            recommendations.append("• Terlalu banyak stopwords - edit untuk padat informasi")
            
        if not recommendations:
            recommendations.append("• ✅ Teks memiliki karakteristik yang baik")
            
        analysis_text += "\n" + "\n".join(recommendations)
        self.analysis_content.configure(text=analysis_text)
        
    def update_keywords_tab(self, results):
        """Update tab kata kunci"""
        keywords_text = "🔑 KATA KUNCI & FREKUENSI\n\n" + "="*50 + "\n\n"
        
        if results['top_words']:
            keywords_text += "📊 5 KATA TERATAS:\n\n"
            for i, (word, freq) in enumerate(results['top_words'].items(), 1):
                bar = "█" * min(freq, 20)  # Batasi panjang bar
                keywords_text += f"{i}. {word.upper():<15} [{freq:3d}x] {bar}\n"
                
            keywords_text += f"\n{'='*50}\n\n"
            keywords_text += "📝 ANALISIS KATA KUNCI:\n\n"
            
            # Analisis berdasarkan kata kunci
            top_words_list = list(results['top_words'].keys())
            if len(top_words_list) >= 3:
                keywords_text += f"• Topik utama berkisar pada: {', '.join(top_words_list[:3])}\n"
                keywords_text += "• Distribusi kata kunci menunjukkan fokus teks\n"
                
        else:
            keywords_text += "Tidak ada kata kunci yang teridentifikasi\n"
            
        self.keywords_content.configure(text=keywords_text)
        
    def update_summary_tab(self, results):
        """Update tab ringkasan"""
        summary_text = f"""
        📄 RINGKASAN TEKS
        
        {'='*50}
        
        📝 RINGKASAN OTOMATIS:
        {results['summary']}
        
        {'='*50}
        
        🏷️ INFORMASI TEKS:
        
        • Bahasa: {results['detected_language']}
        • Waktu Analisis: {results['analysis_timestamp']}
        • ID Analisis: TEX{hash(results['summary']) % 10000:04d}
        
        {'='*50}
        
        💭 CATATAN ANALISIS:
        
        Teks ini memiliki karakteristik sebagai berikut:
        - {results['word_count']} kata dengan {results['unique_words']} kata unik
        - {results['sentence_count']} kalimat terdeteksi
        - Rasio keunikan: {(results['unique_word_ratio'] * 100):.1f}%
        - {results['stopwords_removed']} stopwords dihapus
        
        {'='*50}
        """
        self.summary_content.configure(text=summary_text)
        
    def clear_text(self):
        """Membersihkan text input"""
        self.text_input.delete("1.0", "end")
        self.status_bar.configure(text="✅ Status: Teks dibersihkan")
        
    def run(self):
        """Menjalankan aplikasi"""
        self.root.mainloop()
    
class TextProcessor:
    # class untuk memproses teks
    def __init__(self):
        pass
    
    def count_words(self,text):
        # menghitung jumlah kata
        return 0 #TODO: Implementasi nanti
    
    def count_characters(self,text):
        #menghitung jumalah karakter
        return 0 #TODO: impementasi nanti
    
class AIModel:
    # Class untuk model AI
    def __init__(self):
        pass
    
    def predict_sentiment(self, text):
        # memprediksi sentimen
        return "netral" # TODO: implementasi nanti
    
class DatabaseManager:
    def __init__(self):
        pass
    
    def save_analysis(self, text, result):
        # menyimpan hasil analisis
        pass # TODO: implementasi nanti
    
class HistoryManager:
    """Class untuk manajemen riwayat"""
    def __init__(self):
        pass
        
    def get_history(self):
        """Mengambil riwayat analisis"""
        return []  # TODO: Implementasi nanti

class Dashboard:
    """Class untuk dashboard visualisasi"""
    def __init__(self):
        pass
        
    def display_results(self, data):
        """Menampilkan hasil analisis"""
        pass  # TODO: Implementasi nanti
    
def main():
    """Fungsi utama untuk menjalankan aplikasi"""
    print("🚀 Memulai Mini AI Assistant...")
    print("📁 Struktur folder berhasil dibuat!")
    print("🎯 Tujuan: Aplikasi analisis teks dengan AI")
    print("📊 Fitur: Text processing, Sentiment Analysis, Dashboard")
    print("=" * 50)
    
    app = MiniAIAssistant()
    app.run()
    
if __name__=="__main__":
    main()
    
    
        