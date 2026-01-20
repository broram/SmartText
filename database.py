import sqlite3
from datetime import datetime

class DatabaseManager:
    # class untu mengelola database SQLite
    def __init__(self, db_name = "ai_assistant.db"):
        self.connection = None
        self.db_name = db_name
        
    def connect(self):
        # membuat koneksi kedata base
        pass
    
    def create_tables(self):
        # membuat table2 database
        pass
    
    def save_analysis(self, input_text, result):
        # menyimpan hasil analisis ke database
        pass
    
    def get_history(self):
        return []
    
    def delete_history(self):
        # menghapus riwayat berdasarkan ID
        pass
        