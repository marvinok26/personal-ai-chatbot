import numpy as np
import torch
import torch.nn as nn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class SmartIntentClassifier:
    def __init__(self, text_processor):
        self.text_processor = text_processor
        self.tfidf_vectorizer = None
        self.intent_vectors = {}
        self.fallback_patterns = self._create_fallback_patterns()
        
    def _create_fallback_patterns(self):
        """Create pattern-based fallback classification"""
        return {
            'greeting': [
                'hi', 'hello', 'hey', 'greetings', 'jambo', 'habari', 'mambo',
                'good morning', 'good evening', 'good afternoon'
            ],
            'personal_info': [
                'who are you', 'about yourself', 'tell me about', 'your background',
                'introduce yourself', 'personal information', 'bio'
            ],
            'technical_skills': [
                'technical skills', 'programming languages', 'technologies', 'tech stack',
                'what languages', 'development skills', 'coding skills', 'frameworks'
            ],
            'projects': [
                'your projects', 'what have you built', 'portfolio', 'show me your work',
                'applications', 'development projects', 'things you built'
            ],
            'experience': [
                'work experience', 'job history', 'career path', 'professional experience',
                'where have you worked', 'employment', 'career journey'
            ],
            'football': [
                'football', 'soccer', 'tottenham', 'spurs', 'coys', 'premier league',
                'favorite team', 'football team', 'sports'
            ],
            'rugby': [
                'rugby', 'rugby player', 'high school rugby', 'nationals',
                'rugby experience', 'sports background'
            ],
            'swahili': [
                'swahili', 'kiswahili', 'translate', 'kenya language', 'local language',
                'african language', 'swahili words', 'teach me swahili'
            ],
            'contact': [
                'contact', 'reach out', 'get in touch', 'hire', 'collaborate',
                'email', 'phone', 'linkedin', 'github', 'connect'
            ],
            'motivational': [
                'motivate me', 'inspiration', 'motivational quote', 'inspire me',
                'quote', 'motivation', 'encourage me'
            ],
            'thanks': [
                'thank you', 'thanks', 'appreciate', 'asante', 'grateful',
                'thanks a lot'
            ],
            'goodbye': [
                'bye', 'goodbye', 'see you later', 'farewell', 'kwaheri',
                'take care', 'until next time'
            ]
        }
    
    def setup_tfidf_classifier(self, intents_data):
        """Setup TF-IDF based similarity classifier"""
        all_patterns = []
        intent_labels = []
        
        for intent in intents_data['intents']:
            for pattern in intent['patterns']:
                processed_pattern = ' '.join(
                    self.text_processor.tokenize_and_lemmatize_advanced(pattern)
                )
                all_patterns.append(processed_pattern)
                intent_labels.append(intent['tag'])
        
        # Create TF-IDF vectorizer
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=1000,
            ngram_range=(1, 2),
            stop_words='english'
        )
        
        # Fit and transform patterns
        pattern_vectors = self.tfidf_vectorizer.fit_transform(all_patterns)
        
        # Create average vectors for each intent
        unique_intents = list(set(intent_labels))
        for intent in unique_intents:
            intent_indices = [i for i, label in enumerate(intent_labels) if label == intent]
            intent_pattern_vectors = pattern_vectors[intent_indices]
            self.intent_vectors[intent] = np.mean(intent_pattern_vectors.toarray(), axis=0)
    
    def classify_with_multiple_methods(self, text, model, vocabulary, intents):
        """Classify using multiple methods and combine results"""
        results = {}
        
        # Method 1: Neural network prediction
        nn_intent, nn_confidence = self._classify_with_neural_network(text, model, vocabulary, intents)
        results['neural_network'] = {'intent': nn_intent, 'confidence': nn_confidence}
        
        # Method 2: TF-IDF similarity
        if self.tfidf_vectorizer:
            tfidf_intent, tfidf_confidence = self._classify_with_tfidf(text)
            results['tfidf'] = {'intent': tfidf_intent, 'confidence': tfidf_confidence}
        
        # Method 3: Pattern matching
        pattern_intent, pattern_confidence = self._classify_with_patterns(text)
        results['patterns'] = {'intent': pattern_intent, 'confidence': pattern_confidence}
        
        # Method 4: Keyword-based classification
        keyword_intent, keyword_confidence = self._classify_with_keywords(text)
        results['keywords'] = {'intent': keyword_intent, 'confidence': keyword_confidence}
        
        # Combine results
        final_intent, final_confidence = self._combine_classification_results(results)
        
        return final_intent, final_confidence, results
    
    def _classify_with_neural_network(self, text, model, vocabulary, intents):
        """Original neural network classification"""
        try:
            words = self.text_processor.tokenize_and_lemmatize_advanced(text)
            bag = [1 if word in words else 0 for word in vocabulary]
            
            if not any(bag):  # No recognized words
                return 'greeting', 0.1
            
            bag_tensor = torch.tensor([bag], dtype=torch.float32)
            
            model.eval()
            with torch.no_grad():
                predictions = model(bag_tensor)
                probabilities = torch.softmax(predictions, dim=1)
            
            predicted_class_index = torch.argmax(probabilities, dim=1).item()
            confidence = probabilities[0][predicted_class_index].item()
            predicted_intent = intents[predicted_class_index]
            
            return predicted_intent, confidence
            
        except Exception as e:
            return 'greeting', 0.1
    
    def _classify_with_tfidf(self, text):
        """Classify using TF-IDF similarity"""
        try:
            processed_text = ' '.join(
                self.text_processor.tokenize_and_lemmatize_advanced(text)
            )
            text_vector = self.tfidf_vectorizer.transform([processed_text]).toarray()[0]
            
            similarities = {}
            for intent, intent_vector in self.intent_vectors.items():
                similarity = cosine_similarity([text_vector], [intent_vector])[0][0]
                similarities[intent] = similarity
            
            best_intent = max(similarities, key=similarities.get)
            best_confidence = similarities[best_intent]
            
            return best_intent, best_confidence
            
        except Exception as e:
            return 'greeting', 0.1
    
    def _classify_with_patterns(self, text):
        """Classify using pattern matching"""
        text_lower = text.lower()
        best_score = 0
        best_intent = 'greeting'
        
        for intent, patterns in self.fallback_patterns.items():
            score = 0
            for pattern in patterns:
                if pattern in text_lower:
                    # Give higher score for exact matches
                    if pattern == text_lower.strip():
                        score += 10
                    # Give score based on pattern length (longer = more specific)
                    else:
                        score += len(pattern.split())
            
            if score > best_score:
                best_score = score
                best_intent = intent
        
        # Convert score to confidence (0-1)
        confidence = min(1.0, best_score / 10)
        
        return best_intent, confidence
    
    def _classify_with_keywords(self, text):
        """Classify based on keyword analysis"""
        scores = self.text_processor.calculate_keyword_scores(text)
        
        intent_mapping = {
            'technical': ['technical_skills', 'projects', 'ai_ml', 'mobile_dev', 'devops'],
            'sports': ['football', 'rugby'],
            'personal': ['personal_info', 'experience', 'career_advice']
        }
        
        max_score = max(scores['technical'], scores['sports'], scores['personal'])
        
        if max_score == 0:
            return 'greeting', 0.1
        
        if scores['technical'] == max_score:
            # Choose most likely technical intent based on keywords
            if any(word in text.lower() for word in ['project', 'built', 'application']):
                return 'projects', min(0.8, 0.3 + scores['technical'] * 0.1)
            elif any(word in text.lower() for word in ['skill', 'language', 'framework']):
                return 'technical_skills', min(0.8, 0.3 + scores['technical'] * 0.1)
            else:
                return 'technical_skills', min(0.7, 0.3 + scores['technical'] * 0.1)
        
        elif scores['sports'] == max_score:
            if any(word in text.lower() for word in ['tottenham', 'spurs', 'coys', 'football']):
                return 'football', min(0.9, 0.4 + scores['sports'] * 0.1)
            else:
                return 'rugby', min(0.8, 0.4 + scores['sports'] * 0.1)
        
        elif scores['personal'] == max_score:
            if any(word in text.lower() for word in ['experience', 'work', 'job', 'career']):
                return 'experience', min(0.8, 0.3 + scores['personal'] * 0.1)
            else:
                return 'personal_info', min(0.7, 0.3 + scores['personal'] * 0.1)
        
        return 'greeting', 0.1
    
    def _combine_classification_results(self, results):
        """Intelligently combine results from different classification methods"""
        # Weight the methods based on reliability
        weights = {
            'neural_network': 0.35,
            'tfidf': 0.25,
            'patterns': 0.25,
            'keywords': 0.15
        }
        
        # Calculate weighted votes
        intent_scores = {}
        
        for method, weight in weights.items():
            if method in results:
                intent = results[method]['intent']
                confidence = results[method]['confidence']
                weighted_score = confidence * weight
                
                if intent in intent_scores:
                    intent_scores[intent] += weighted_score
                else:
                    intent_scores[intent] = weighted_score
        
        if not intent_scores:
            return 'greeting', 0.1
        
        # Find best intent
        best_intent = max(intent_scores, key=intent_scores.get)
        best_score = intent_scores[best_intent]
        
        # Calculate final confidence
        final_confidence = min(0.95, best_score)
        
        # Apply confidence boosts for consistent predictions
        consistent_predictions = [r['intent'] for r in results.values() if r['intent'] == best_intent]
        if len(consistent_predictions) >= 3:
            final_confidence = min(0.95, final_confidence + 0.1)
        
        # Apply confidence penalty for very low scores
        if final_confidence < 0.2:
            final_confidence = max(0.1, final_confidence * 0.5)
        
        return best_intent, final_confidence
    
    def handle_long_text_classification(self, text, model, vocabulary, intents):
        """Special handling for long text inputs"""
        # Extract intent hints first
        hints = self.text_processor.extract_intent_hints(text)
        
        # If text is reasonably short, use normal classification
        if len(text.split()) <= 30:
            return self.classify_with_multiple_methods(text, model, vocabulary, intents)
        
        # For long text, segment and classify each segment
        segments = self.text_processor.segment_long_text(text, max_length=25)
        
        segment_results = []
        for segment in segments:
            intent, confidence, details = self.classify_with_multiple_methods(
                segment, model, vocabulary, intents
            )
            segment_results.append({
                'segment': segment,
                'intent': intent,
                'confidence': confidence,
                'details': details
            })
        
        # Combine segment results
        final_intent, final_confidence = self._combine_segment_results(
            segment_results, hints
        )
        
        return final_intent, final_confidence, segment_results
    
    def _combine_segment_results(self, segment_results, hints):
        """Combine results from multiple text segments"""
        # Weight segments by confidence and relevance
        intent_votes = {}
        total_weight = 0
        
        for result in segment_results:
            intent = result['intent']
            confidence = result['confidence']
            segment_length = len(result['segment'].split())
            
            # Weight by confidence and segment importance
            weight = confidence * (1 + segment_length / 50)  # Longer segments get slightly more weight
            
            if intent in intent_votes:
                intent_votes[intent] += weight
            else:
                intent_votes[intent] = weight
            
            total_weight += weight
        
        if not intent_votes:
            return 'greeting', 0.1
        
        # Normalize votes
        for intent in intent_votes:
            intent_votes[intent] /= total_weight
        
        # Apply hints boost
        if hints['intent_type'] != 'general':
            hint_intents = {
                'technical': ['technical_skills', 'projects', 'ai_ml', 'mobile_dev', 'devops'],
                'sports': ['football', 'rugby'],
                'personal': ['personal_info', 'experience', 'contact']
            }
            
            if hints['intent_type'] in hint_intents:
                for intent in hint_intents[hints['intent_type']]:
                    if intent in intent_votes:
                        intent_votes[intent] *= (1 + hints['confidence'])
        
        # Find best intent
        best_intent = max(intent_votes, key=intent_votes.get)
        best_confidence = intent_votes[best_intent]
        
        # Apply final confidence adjustments
        final_confidence = min(0.9, best_confidence)
        
        # Boost confidence if multiple segments agree
        consistent_count = sum(1 for r in segment_results if r['intent'] == best_intent)
        if consistent_count >= len(segment_results) * 0.6:  # 60% agreement
            final_confidence = min(0.95, final_confidence + 0.1)
        
        return best_intent, final_confidence