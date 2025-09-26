
def preprocess_text(text):
    """Text preprocessing function"""
    import re
    import nltk
    from nltk.corpus import stopwords
    from nltk.stem import PorterStemmer
    from nltk.tokenize import word_tokenize
    
    # Initialize tools (do this once in your application)
    stop_words = set(stopwords.words('english'))
    stemmer = PorterStemmer()
    
    # Preprocessing steps
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    tokens = word_tokenize(text)
    tokens = [word for word in tokens if word not in stop_words and len(word) > 2]
    tokens = [stemmer.stem(word) for word in tokens]
    return ' '.join(tokens)
