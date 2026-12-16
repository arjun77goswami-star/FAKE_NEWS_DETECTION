import os
import re
import string
import nltk

# Ensure local project-bundled NLTK data is checked first for 100% offline support
_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_LOCAL_NLTK = os.path.join(_PROJECT_ROOT, 'data', 'nltk_data')
if os.path.exists(_LOCAL_NLTK) and _LOCAL_NLTK not in nltk.data.path:
    nltk.data.path.insert(0, _LOCAL_NLTK)

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# Ensure NLTK stopwords are loaded (works completely offline with bundled data)
try:
    stop_words = set(stopwords.words('english'))
except LookupError:
    try:
        nltk.download('stopwords', quiet=True)
        stop_words = set(stopwords.words('english'))
    except Exception:
        # Fallback offline stopword set in extreme isolated environments
        stop_words = {
            'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', "you're",
            "you've", "you'll", "you'd", 'your', 'yours', 'yourself', 'yourselves', 'he',
            'him', 'his', 'himself', 'she', "she's", 'her', 'hers', 'herself', 'it', "it's",
            'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves', 'what', 'which',
            'who', 'whom', 'this', 'that', "that'll", 'these', 'those', 'am', 'is', 'are',
            'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'having', 'do',
            'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because',
            'as', 'until', 'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against',
            'between', 'into', 'through', 'during', 'before', 'after', 'above', 'below',
            'to', 'from', 'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again',
            'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how',
            'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such',
            'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 's',
            't', 'can', 'will', 'just', 'don', "don't", 'should', "should've", 'now', 'd',
            'll', 'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 'couldn', "couldn't"
        }

stemmer = PorterStemmer()

def clean_text(text: str) -> str:
    """
    Performs NLP preprocessing on text:
    1. Converts text to lowercase
    2. Removes HTML tags and URLs
    3. Removes numbers, punctuation, and special characters
    4. Removes NLTK stopwords
    5. Applies stemming using PorterStemmer
    """
    if not isinstance(text, str):
        return ""
    
    # Lowercase
    text = text.lower()
    
    # Remove URLs
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    
    # Remove HTML tags
    text = re.sub(r'<.*?>', '', text)
    
    # Remove punctuation and special characters (keep alphabetic characters and spaces)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    
    # Tokenize by whitespace
    words = text.split()
    
    # Remove stopwords and apply stemming
    cleaned_words = [stemmer.stem(word) for word in words if word not in stop_words and len(word) > 1]
    
    return " ".join(cleaned_words)

if __name__ == "__main__":
    sample_text = "BREAKING NEWS: Shocking discovery found at http://example.com! Scientists confirm miraculous cure! <p>Read more</p>"
    print("Original Text:", sample_text)
    print("Cleaned Text:", clean_text(sample_text))
