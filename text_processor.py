import re
import nltk
from nltk.corpus import stopwords
from collections import Counter
import string

class AdvancedTextProcessor:
    def __init__(self):
        try:
            self.stop_words = set(stopwords.words('english'))
        except:
            self.stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
            
        self.swahili_stopwords = {
            'na', 'ya', 'wa', 'la', 'za', 'ni', 'si', 'kwa', 'katika', 'au', 'lakini',
            'pia', 'tu', 'kabisa', 'sana', 'kidogo', 'kila', 'yote', 'hii', 'hilo',
            'ile', 'hao', 'wale', 'hawa', 'hizi', 'hizo'
        }
        
        # Load Swahili patterns
        self.swahili_patterns = self._load_swahili_patterns()
        
        # Technical keywords with weights
        self.technical_keywords = {
            'react': 3, 'javascript': 3, 'python': 3, 'node': 3, 'django': 2,
            'laravel': 2, 'php': 2, 'mysql': 2, 'mongodb': 2, 'docker': 2,
            'aws': 2, 'linux': 2, 'nginx': 2, 'api': 2, 'frontend': 2,
            'backend': 2, 'fullstack': 3, 'mobile': 2, 'flutter': 2,
            'typescript': 2, 'vue': 2, 'angular': 2, 'express': 2,
            'fastapi': 2, 'flask': 2, 'redis': 2, 'postgresql': 2
        }
        
        # Sports keywords
        self.sports_keywords = {
            'tottenham': 4, 'spurs': 4, 'coys': 5, 'football': 3, 'soccer': 3,
            'rugby': 4, 'premier': 2, 'league': 2, 'kane': 3, 'son': 3
        }
        
        # Personal/location keywords  
        self.personal_keywords = {
            'marvin': 5, 'nairobi': 3, 'kenya': 3, 'african': 2, 'experience': 2,
            'project': 2, 'work': 2, 'career': 2, 'advice': 2, 'skill': 2
        }
    
    def _load_swahili_patterns(self):
        return {
            'greetings': ['jambo', 'habari', 'mambo', 'hujambo', 'sijambo', 'salama', 'hodi'],
            'responses': ['nzuri', 'mzuri', 'poa', 'sawa', 'freshi', 'fit'],
            'questions': ['nini', 'gani', 'wapi', 'lini', 'je', 'vipi', 'aje', 'namna'],
            'thanks': ['asante', 'shukran', 'hongera'],
            'goodbye': ['kwaheri', 'tutaonana', 'baadaye', 'usiku mwema'],
            'common': ['sana', 'kidogo', 'kabisa', 'tu', 'pia', 'lakini', 'kwa', 'ya', 'wa']
        }
    
    def clean_text(self, text):
        """Clean and normalize text"""
        # Convert to lowercase
        text = text.lower().strip()
        
        # Remove extra whitespace and normalize
        text = re.sub(r'\s+', ' ', text)
        
        # Remove URLs
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Handle contractions
        contractions = {
            "won't": "will not", "can't": "cannot", "n't": " not",
            "'re": " are", "'ve": " have", "'ll": " will", "'d": " would",
            "'m": " am", "let's": "let us", "that's": "that is",
            "what's": "what is", "where's": "where is", "how's": "how is"
        }
        
        for contraction, expansion in contractions.items():
            text = text.replace(contraction, expansion)
        
        return text
    
    def detect_advanced_language(self, text):
        """Advanced language detection with confidence scoring"""
        text_lower = text.lower()
        words = text_lower.split()
        
        swahili_score = 0
        total_words = len(words)
        
        for category, patterns in self.swahili_patterns.items():
            for pattern in patterns:
                if pattern in text_lower:
                    swahili_score += 2 if category in ['greetings', 'questions'] else 1
        
        # Check for Swahili word patterns
        swahili_indicators = ['una', 'ana', 'tuna', 'mna', 'wa', 'ni', 'si', 'la', 'ya', 'za']
        for indicator in swahili_indicators:
            if any(indicator in word for word in words):
                swahili_score += 0.5
        
        confidence = min(swahili_score / max(total_words, 1), 1.0)
        return confidence > 0.3, confidence
    
    def detect_technical_context(self, text):
        """Detect technical topics and complexity level"""
        text_lower = text.lower()
        technical_score = 0
        detected_categories = []
        
        for category, patterns in self.technical_keywords.items():
            if category in text_lower:
                technical_score += patterns
                if 'programming' not in detected_categories:
                    detected_categories.append('programming')
        
        return technical_score > 0, detected_categories, technical_score
    
    def detect_emotion_and_intent(self, text):
        """Detect emotional tone and intent complexity"""
        text_lower = text.lower()
        emotions = []
        
        emotion_patterns = {
            'positive': ['great', 'awesome', 'excellent', 'amazing', 'fantastic', 'wonderful', 'cool', 'nice'],
            'negative': ['bad', 'terrible', 'awful', 'horrible', 'disappointed', 'frustrated', 'confused'],
            'excited': ['excited', 'thrilled', 'pumped', 'eager', 'enthusiastic'],
            'curious': ['curious', 'wondering', 'interested', 'how does', 'tell me more', 'explain']
        }
        
        for emotion, patterns in emotion_patterns.items():
            for pattern in patterns:
                if pattern in text_lower:
                    emotions.append(emotion)
        
        # Intent complexity analysis
        question_words = ['what', 'how', 'why', 'when', 'where', 'who', 'which', 'can', 'could', 'would']
        is_question = any(word in text_lower for word in question_words)
        
        complexity = 'simple'
        if len(text.split()) > 10:
            complexity = 'complex'
        elif is_question or emotions:
            complexity = 'medium'
        
        return emotions, is_question, complexity
    
    def extract_entities(self, text):
        """Extract relevant entities and keywords"""
        text_lower = text.lower()
        entities = {
            'technologies': [],
            'companies': [],
            'locations': [],
            'sports': [],
            'time_references': []
        }
        
        # Technology entities
        tech_terms = ['react', 'python', 'javascript', 'node', 'django', 'laravel', 'php', 'mysql', 'mongodb']
        for term in tech_terms:
            if term in text_lower:
                entities['technologies'].append(term)
        
        # Company entities
        companies = ['pay serve', 'belva digital', 'deveint', 'soft iq', 'tottenham', 'spurs']
        for company in companies:
            if company in text_lower:
                entities['companies'].append(company)
        
        # Location entities
        locations = ['nairobi', 'kenya', 'africa', 'london', 'north london']
        for location in locations:
            if location in text_lower:
                entities['locations'].append(location)
        
        # Sports entities
        sports = ['football', 'soccer', 'rugby', 'tottenham', 'spurs', 'coys']
        for sport in sports:
            if sport in text_lower:
                entities['sports'].append(sport)
        
        # Time references
        time_refs = ['today', 'now', 'current', 'recent', 'latest', 'future', 'past']
        for ref in time_refs:
            if ref in text_lower:
                entities['time_references'].append(ref)
        
        return entities
    
    def extract_key_phrases(self, text):
        """Extract meaningful phrases from long text"""
        # Split into sentences
        sentences = re.split(r'[.!?]+', text)
        
        key_phrases = []
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) < 5:  # Skip very short fragments
                continue
                
            # Extract noun phrases and technical terms
            words = sentence.split()
            
            # Look for technical combinations
            for i in range(len(words) - 1):
                bigram = f"{words[i]} {words[i+1]}"
                if any(tech in bigram for tech in ['react native', 'machine learning', 'web development', 'mobile app', 'data science']):
                    key_phrases.append(bigram)
            
            # Extract individual important words
            for word in words:
                word = word.strip(string.punctuation)
                if (len(word) > 3 and 
                    word not in self.stop_words and 
                    word not in self.swahili_stopwords and
                    word.isalpha()):
                    key_phrases.append(word)
        
        return key_phrases
    
    def calculate_keyword_scores(self, text):
        """Calculate scores for different intent categories"""
        words = text.lower().split()
        
        scores = {
            'technical': 0,
            'sports': 0,
            'personal': 0,
            'swahili': 0,
            'question': 0
        }
        
        # Technical score
        for word in words:
            word = word.strip(string.punctuation)
            if word in self.technical_keywords:
                scores['technical'] += self.technical_keywords[word]
        
        # Sports score
        for word in words:
            word = word.strip(string.punctuation)
            if word in self.sports_keywords:
                scores['sports'] += self.sports_keywords[word]
        
        # Personal score
        for word in words:
            word = word.strip(string.punctuation)
            if word in self.personal_keywords:
                scores['personal'] += self.personal_keywords[word]
        
        # Swahili detection
        swahili_indicators = ['habari', 'jambo', 'mambo', 'asante', 'karibu', 'nini', 'gani', 'vipi']
        for indicator in swahili_indicators:
            if indicator in text.lower():
                scores['swahili'] += 2
        
        # Question detection
        question_words = ['what', 'how', 'why', 'when', 'where', 'who', 'which', 'can', 'could', 'would', 'should']
        question_marks = text.count('?')
        scores['question'] = sum(1 for word in words if word.strip(string.punctuation) in question_words) + question_marks
        
        return scores
    
    def segment_long_text(self, text, max_length=50):
        """Break long text into meaningful segments"""
        if len(text.split()) <= max_length:
            return [text]
        
        # Split by sentences first
        sentences = re.split(r'[.!?]+', text)
        segments = []
        current_segment = ""
        
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
                
            if len((current_segment + " " + sentence).split()) <= max_length:
                current_segment += " " + sentence if current_segment else sentence
            else:
                if current_segment:
                    segments.append(current_segment.strip())
                current_segment = sentence
        
        if current_segment:
            segments.append(current_segment.strip())
        
        # If still too long, split by clauses
        final_segments = []
        for segment in segments:
            if len(segment.split()) > max_length:
                # Split by commas and conjunctions
                clauses = re.split(r'[,;]|(?:\s+(?:and|but|or|because|since|although|while|if|when|where)\s+)', segment)
                for clause in clauses:
                    clause = clause.strip()
                    if clause and len(clause.split()) > 3:
                        final_segments.append(clause)
            else:
                final_segments.append(segment)
        
        return final_segments if final_segments else [text[:200]]  # Fallback
    
    def extract_intent_hints(self, text):
        """Extract hints about user intent from text structure and content"""
        hints = {
            'intent_type': 'general',
            'confidence': 0.5,
            'key_topics': [],
            'is_question': False,
            'sentiment': 'neutral'
        }
        
        scores = self.calculate_keyword_scores(text)
        
        # Determine primary intent
        max_score = max(scores['technical'], scores['sports'], scores['personal'])
        if max_score > 0:
            if scores['technical'] == max_score:
                hints['intent_type'] = 'technical'
                hints['confidence'] = min(0.9, 0.5 + (scores['technical'] * 0.1))
            elif scores['sports'] == max_score:
                hints['intent_type'] = 'sports'
                hints['confidence'] = min(0.9, 0.5 + (scores['sports'] * 0.1))
            elif scores['personal'] == max_score:
                hints['intent_type'] = 'personal'
                hints['confidence'] = min(0.9, 0.5 + (scores['personal'] * 0.1))
        
        # Extract key topics
        key_phrases = self.extract_key_phrases(text)
        word_freq = Counter(key_phrases)
        hints['key_topics'] = [word for word, freq in word_freq.most_common(5)]
        
        # Question detection
        hints['is_question'] = scores['question'] > 0 or '?' in text
        
        # Sentiment analysis (basic)
        positive_words = ['good', 'great', 'amazing', 'awesome', 'excellent', 'love', 'like', 'best']
        negative_words = ['bad', 'terrible', 'hate', 'worst', 'awful', 'horrible', 'stupid']
        
        text_words = text.lower().split()
        positive_count = sum(1 for word in text_words if word in positive_words)
        negative_count = sum(1 for word in text_words if word in negative_words)
        
        if positive_count > negative_count:
            hints['sentiment'] = 'positive'
        elif negative_count > positive_count:
            hints['sentiment'] = 'negative'
        
        return hints
    
    def tokenize_and_lemmatize_advanced(self, text):
        """Advanced tokenization with better handling of technical terms"""
        try:
            lemmatizer = nltk.WordNetLemmatizer()
        except:
            # Fallback if NLTK isn't fully available
            return self._simple_tokenize(text)
        
        # Preserve technical terms and compound words
        technical_terms = ['react native', 'machine learning', 'web development', 'data science', 
                          'artificial intelligence', 'user interface', 'user experience']
        
        protected_terms = {}
        for i, term in enumerate(technical_terms):
            if term in text.lower():
                placeholder = f"TECH_TERM_{i}"
                text = text.replace(term, placeholder)
                protected_terms[placeholder] = term.replace(' ', '_')
        
        # Tokenize
        try:
            words = nltk.word_tokenize(text)
        except:
            words = text.split()
        
        # Lemmatize and filter
        processed_words = []
        for word in words:
            word = word.lower()
            
            # Restore protected terms
            if word in protected_terms:
                processed_words.append(protected_terms[word])
            elif (word.isalnum() and 
                  len(word) > 2 and 
                  word not in self.stop_words and 
                  word not in self.swahili_stopwords):
                try:
                    lemmatized = lemmatizer.lemmatize(word)
                    processed_words.append(lemmatized)
                except:
                    processed_words.append(word)
        
        return processed_words
    
    def _simple_tokenize(self, text):
        """Simple tokenization fallback"""
        words = text.lower().split()
        return [word.strip(string.punctuation) for word in words 
                if len(word) > 2 and word not in self.stop_words and word not in self.swahili_stopwords]