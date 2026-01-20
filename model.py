class AIModel:
    # Class untk model machine learning sederhana
    
    def __init__(self):
        self.model = None
        self.is_treined = False
        
    def train(self, x, y):
        # melatih model
        pass
    
    def predict_sentiment(self, text):
        """Memprediksi sentimen: positif/netral/negatif"""
        return "netral"
    
    def classify_topic(self, text):
        # Mengklasifikasikan topik: pendidikan/teknologi/olahraga/umum
        return "umum"
    
    def load_model(self, path):
        # membuat model dari file
        pass
    
    def save_model(self, path):
        # menyimpan model ke file
        pass
    