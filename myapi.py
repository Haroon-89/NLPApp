import paralleldots

class API:
    def __init__(self):
        paralleldots.set_api_key('YOUR_API_KEY')

    def sentiment_analysis(self, text):
        response = paralleldots.sentiment(text)
        return response
    
    def ner(self, text):
        response = paralleldots.ner(text):
        return response
    
    def emotion_detection(self, text):
        response = paralleldots.emotion(text)
        return response