import os
import json
import random
import datetime
import time
import sys

import nltk
import numpy as np

import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset

# Import our modular components
from text_processor import AdvancedTextProcessor
from intent_classifier import SmartIntentClassifier  
from response_generator import IntelligentResponseGenerator
from marvin_functions import *

# Function to ensure NLTK data is downloaded
def ensure_nltk_data():
    try:
        nltk.data.find('tokenizers/punkt_tab')
        nltk.data.find('corpora/wordnet')
        nltk.data.find('corpora/omw-1.4')
        nltk.data.find('corpora/stopwords')
    except LookupError:
        print("Downloading required NLTK data...")
        nltk.download('punkt_tab', quiet=True)
        nltk.download('wordnet', quiet=True)
        nltk.download('omw-1.4', quiet=True)
        nltk.download('stopwords', quiet=True)
        print("NLTK data downloaded successfully!")

ensure_nltk_data()

class RobustChatbotModel(nn.Module):
    """Enhanced neural network with better architecture for handling complex inputs"""
    def __init__(self, input_size, output_size, hidden_sizes=[512, 256, 128], dropout_rate=0.3):
        super(RobustChatbotModel, self).__init__()
        
        layers = []
        prev_size = input_size
        
        for i, hidden_size in enumerate(hidden_sizes):
            layers.extend([
                nn.Linear(prev_size, hidden_size),
                nn.BatchNorm1d(hidden_size),
                nn.ReLU(),
                nn.Dropout(dropout_rate)
            ])
            prev_size = hidden_size
        
        # Output layer
        layers.append(nn.Linear(prev_size, output_size))
        
        self.network = nn.Sequential(*layers)
        
        # Add attention mechanism for better context understanding
        # Make sure embed_dim is divisible by num_heads
        self.use_attention = input_size >= 64 and input_size % 8 == 0
        
        if self.use_attention:
            self.attention = nn.MultiheadAttention(embed_dim=input_size, num_heads=8, batch_first=True)
        else:
            # Use a simpler attention mechanism or skip attention
            if input_size >= 64:
                # Find the largest divisor of input_size that works with attention
                for num_heads in [4, 2, 1]:
                    if input_size % num_heads == 0:
                        self.attention = nn.MultiheadAttention(embed_dim=input_size, num_heads=num_heads, batch_first=True)
                        self.use_attention = True
                        break
            
            if not hasattr(self, 'attention'):
                self.use_attention = False
        
    def forward(self, x):
        if self.use_attention and len(x.shape) == 2:
            # Add sequence dimension for attention
            x_expanded = x.unsqueeze(1)  # [batch, 1, features]
            
            # Apply self-attention
            attended, _ = self.attention(x_expanded, x_expanded, x_expanded)
            x = attended.squeeze(1)  # [batch, features]
        
        return self.network(x)

class MarvinModularChatbot:
    """Main chatbot class integrating all modular components"""
    
    def __init__(self, intents_path, function_mappings=None, typing_speed=0.02):
        self.intents_path = intents_path
        self.function_mappings = function_mappings or {}
        self.typing_speed = typing_speed
        
        # Initialize modular components
        self.text_processor = AdvancedTextProcessor()
        self.intent_classifier = SmartIntentClassifier(self.text_processor)
        self.response_generator = IntelligentResponseGenerator(
            self.text_processor, self.function_mappings
        )
        
        # Model and training data
        self.model = None
        self.vocabulary = []
        self.intents = []
        self.intents_responses = {}
        self.documents = []
        self.X = None
        self.y = None
        
        # Enhanced conversation tracking
        self.conversation_memory = []
        self.user_profile = {
            'preferred_language': 'auto',
            'topics_of_interest': set(),
            'interaction_style': 'normal'
        }
    
    def parse_intents(self):
        """Parse intents with enhanced text processing"""
        if not os.path.exists(self.intents_path):
            raise FileNotFoundError(f"Intents file not found: {self.intents_path}")
        
        with open(self.intents_path, 'r', encoding='utf-8') as f:
            intents_data = json.load(f)
        
        # Setup TF-IDF classifier
        self.intent_classifier.setup_tfidf_classifier(intents_data)
        
        for intent in intents_data['intents']:
            if intent['tag'] not in self.intents:
                self.intents.append(intent['tag'])
                self.intents_responses[intent['tag']] = intent['responses']
            
            for pattern in intent['patterns']:
                # Use advanced tokenization
                pattern_words = self.text_processor.tokenize_and_lemmatize_advanced(pattern)
                self.vocabulary.extend(pattern_words)
                self.documents.append((pattern_words, intent['tag']))
        
        # Remove duplicates and sort
        self.vocabulary = sorted(set(self.vocabulary))
        print(f"Processed {len(self.documents)} patterns with {len(self.vocabulary)} unique words")
    
    def prepare_data(self):
        """Prepare training data with enhanced feature engineering"""
        bags = []
        indices = []
        
        for document in self.documents:
            words, intent_tag = document
            
            # Create enhanced bag of words
            bag = self._create_enhanced_bag_of_words(words)
            
            intent_index = self.intents.index(intent_tag)
            
            bags.append(bag)
            indices.append(intent_index)
        
        self.X = np.array(bags, dtype=np.float32)
        self.y = np.array(indices)
        
        print(f"Training data shape: {self.X.shape}, Output classes: {len(self.intents)}")
    
    def _create_enhanced_bag_of_words(self, words):
        """Create enhanced bag of words with TF-IDF weighting"""
        bag = [0] * len(self.vocabulary)
        
        # Count word frequencies
        word_counts = {}
        for word in words:
            word_counts[word] = word_counts.get(word, 0) + 1
        
        # Create weighted bag
        for word, count in word_counts.items():
            if word in self.vocabulary:
                idx = self.vocabulary.index(word)
                # Use log(1 + count) for TF weighting
                bag[idx] = np.log(1 + count)
        
        return bag
    
    def train_model(self, batch_size=32, lr=0.001, epochs=200, validation_split=0.2):
        """Enhanced training with validation and early stopping"""
        
        # Split data for validation
        n_val = int(len(self.X) * validation_split)
        indices = np.random.permutation(len(self.X))
        
        train_indices = indices[n_val:]
        val_indices = indices[:n_val]
        
        X_train, X_val = self.X[train_indices], self.X[val_indices]
        y_train, y_val = self.y[train_indices], self.y[val_indices]
        
        # Create data loaders
        train_dataset = TensorDataset(
            torch.tensor(X_train, dtype=torch.float32),
            torch.tensor(y_train, dtype=torch.long)
        )
        val_dataset = TensorDataset(
            torch.tensor(X_val, dtype=torch.float32),
            torch.tensor(y_val, dtype=torch.long)
        )
        
        train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
        val_loader = DataLoader(val_dataset, batch_size=batch_size, shuffle=False)
        
        # Initialize model
        self.model = RobustChatbotModel(self.X.shape[1], len(self.intents))
        
        # Loss and optimizer
        criterion = nn.CrossEntropyLoss()
        optimizer = optim.AdamW(self.model.parameters(), lr=lr, weight_decay=0.01)
        scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, patience=15, factor=0.5)
        
        # Training loop with early stopping
        best_val_loss = float('inf')
        patience_counter = 0
        patience_limit = 25
        
        train_losses = []
        val_losses = []
        
        for epoch in range(epochs):
            # Training phase
            self.model.train()
            train_loss = 0.0
            
            for batch_X, batch_y in train_loader:
                optimizer.zero_grad()
                outputs = self.model(batch_X)
                loss = criterion(outputs, batch_y)
                loss.backward()
                
                # Gradient clipping
                torch.nn.utils.clip_grad_norm_(self.model.parameters(), max_norm=1.0)
                
                optimizer.step()
                train_loss += loss.item()
            
            # Validation phase
            self.model.eval()
            val_loss = 0.0
            correct = 0
            total = 0
            
            with torch.no_grad():
                for batch_X, batch_y in val_loader:
                    outputs = self.model(batch_X)
                    loss = criterion(outputs, batch_y)
                    val_loss += loss.item()
                    
                    # Calculate accuracy
                    _, predicted = torch.max(outputs.data, 1)
                    total += batch_y.size(0)
                    correct += (predicted == batch_y).sum().item()
            
            avg_train_loss = train_loss / len(train_loader)
            avg_val_loss = val_loss / len(val_loader)
            accuracy = 100 * correct / total
            
            train_losses.append(avg_train_loss)
            val_losses.append(avg_val_loss)
            
            # Learning rate scheduling
            scheduler.step(avg_val_loss)
            
            # Early stopping check
            if avg_val_loss < best_val_loss:
                best_val_loss = avg_val_loss
                patience_counter = 0
                # Save best model
                torch.save(self.model.state_dict(), 'best_model_temp.pth')
            else:
                patience_counter += 1
            
            # Print progress
            if epoch % 10 == 0 or patience_counter == 0:
                print(f"Epoch {epoch+1}/{epochs} - Train Loss: {avg_train_loss:.4f}, "
                      f"Val Loss: {avg_val_loss:.4f}, Accuracy: {accuracy:.2f}%, "
                      f"LR: {optimizer.param_groups[0]['lr']:.6f}")
            
            # Early stopping
            if patience_counter >= patience_limit:
                print(f"Early stopping at epoch {epoch+1}")
                break
        
        # Load best model
        if os.path.exists('best_model_temp.pth'):
            self.model.load_state_dict(torch.load('best_model_temp.pth', weights_only=True))
            os.remove('best_model_temp.pth')
        
        print(f"Training completed! Best validation loss: {best_val_loss:.4f}")
    
    def save_model(self, model_path, dimensions_path):
        """Save model and metadata"""
        torch.save(self.model.state_dict(), model_path)
        
        metadata = {
            'input_size': self.X.shape[1],
            'output_size': len(self.intents),
            'vocabulary': self.vocabulary,
            'intents': self.intents,
            'intents_responses': self.intents_responses,
            'model_architecture': {
                'type': 'RobustChatbotModel',
                'hidden_sizes': [512, 256, 128],
                'dropout_rate': 0.3
            },
            'training_info': {
                'total_patterns': len(self.documents),
                'vocabulary_size': len(self.vocabulary),
                'created_at': datetime.datetime.now().isoformat()
            }
        }
        
        with open(dimensions_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, ensure_ascii=False, indent=2)
        
        print(f"Model saved to {model_path}")
        print(f"Metadata saved to {dimensions_path}")
    
    def load_model(self, model_path, dimensions_path):
        """Load model and metadata"""
        with open(dimensions_path, 'r', encoding='utf-8') as f:
            metadata = json.load(f)
        
        # Handle both old and new format
        if 'vocabulary' not in metadata:
            print("Old model format detected. Parsing intents...")
            self.parse_intents()
        else:
            self.vocabulary = metadata['vocabulary']
            self.intents = metadata['intents']
            self.intents_responses = metadata['intents_responses']
            
            # Setup TF-IDF classifier if possible
            if os.path.exists(self.intents_path):
                with open(self.intents_path, 'r', encoding='utf-8') as f:
                    intents_data = json.load(f)
                self.intent_classifier.setup_tfidf_classifier(intents_data)
        
        # Initialize and load model
        input_size = metadata['input_size']
        output_size = metadata['output_size']
        
        self.model = RobustChatbotModel(input_size, output_size)
        self.model.load_state_dict(torch.load(model_path, weights_only=True))
        self.model.eval()
        
        print(f"Model loaded successfully!")
        print(f"Vocabulary size: {len(self.vocabulary)}")
        print(f"Intent classes: {len(self.intents)}")
    
    def process_message_advanced(self, input_message):
        """Advanced message processing with modular components"""
        try:
            # Update conversation memory
            self.conversation_memory.append({
                'timestamp': datetime.datetime.now(),
                'user_input': input_message,
                'raw_length': len(input_message)
            })
            
            # Keep only last 20 interactions
            if len(self.conversation_memory) > 20:
                self.conversation_memory.pop(0)
            
            # Show thinking animation
            self.show_enhanced_thinking()
            
            # Preprocess text
            cleaned_text = self.text_processor.clean_text(input_message)
            
            # Handle long inputs specially
            if len(input_message.split()) > 25:
                return self._process_long_message(cleaned_text)
            
            # Classify intent using multiple methods
            intent, confidence, classification_details = self.intent_classifier.classify_with_multiple_methods(
                cleaned_text, self.model, self.vocabulary, self.intents
            )
            
            # Generate contextual response
            response = self.response_generator.generate_contextual_response(
                intent, cleaned_text, confidence, classification_details
            )
            
            # Update user profile
            self._update_user_profile(cleaned_text, intent, confidence)
            
            # Add to conversation memory
            self.conversation_memory[-1].update({
                'intent': intent,
                'confidence': confidence,
                'response': response
            })
            
            return response
            
        except Exception as e:
            print(f"Error processing message: {e}")
            return "Sorry, I encountered an error processing your message. Could you try rephrasing that? 😅"
    
    def _process_long_message(self, text):
        """Special processing for long messages"""
        try:
            intent, confidence, segment_results = self.intent_classifier.handle_long_text_classification(
                text, self.model, self.vocabulary, self.intents
            )
            
            # Generate response for long text
            response = self.response_generator.generate_contextual_response(
                intent, text, confidence, segment_results
            )
            
            # Add info about text processing
            is_swahili, _ = self.text_processor.detect_advanced_language(text)
            
            if confidence < 0.4:
                if is_swahili:
                    response += "\n\n💡 **Kidokezo**: Maswali mafupi husaidia kupata majibu bora zaidi!"
                else:
                    response += "\n\n💡 **Tip**: Shorter, focused questions help me give you better answers!"
            
            return response
            
        except Exception as e:
            return "I see you've written quite a bit! Could you break that down into smaller questions for better responses? 😊"
    
    def _update_user_profile(self, text, intent, confidence):
        """Update user profile based on interactions"""
        # Detect preferred language
        is_swahili, swahili_conf = self.text_processor.detect_advanced_language(text)
        if is_swahili and swahili_conf > 0.6:
            self.user_profile['preferred_language'] = 'swahili'
        elif not is_swahili:
            self.user_profile['preferred_language'] = 'english'
        
        # Track topics of interest
        if confidence > 0.6:
            self.user_profile['topics_of_interest'].add(intent)
        
        # Determine interaction style
        if len(text.split()) > 15:
            self.user_profile['interaction_style'] = 'detailed'
        elif len(text.split()) < 5:
            self.user_profile['interaction_style'] = 'brief'
    
    def show_enhanced_thinking(self):
        """Enhanced thinking animation with variety"""
        thinking_styles = [
            ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏'],
            ['◐', '◓', '◑', '◒'],
            ['⣾', '⣽', '⣻', '⢿', '⡿', '⣟', '⣯', '⣷'],
            ['●', '○', '◉', '○']
        ]
        
        thinking_chars = random.choice(thinking_styles)
        thinking_messages = [
            "Processing...", "Thinking...", "Analyzing...", 
            "Understanding...", "Generating response..."
        ]
        
        thinking_msg = random.choice(thinking_messages)
        thinking_duration = random.uniform(0.8, 1.5)
        start_time = time.time()
        
        while time.time() - start_time < thinking_duration:
            for char in thinking_chars:
                if time.time() - start_time >= thinking_duration:
                    break
                print(f'\r{char} {thinking_msg}', end='', flush=True)
                time.sleep(0.1)
        
        print('\r' + ' ' * (len(thinking_msg) + 5) + '\r', end='')
    
    def type_text_enhanced(self, text):
        """Enhanced typing with natural pauses and emphasis"""
        emphasis_chars = ['!', '?', ':', ';']
        
        for i, char in enumerate(text):
            print(char, end='', flush=True)
            
            # Variable pause based on character type
            if char in '.!?':
                time.sleep(self.typing_speed * 12)  # Long pause for sentence endings
            elif char in ',;:':
                time.sleep(self.typing_speed * 6)   # Medium pause for commas
            elif char == ' ':
                time.sleep(self.typing_speed * 3)   # Short pause for spaces
            elif char in emphasis_chars:
                time.sleep(self.typing_speed * 4)   # Emphasis pause
            elif char.isupper() and i > 0 and text[i-1] == ' ':
                time.sleep(self.typing_speed * 2)   # Pause before capitals
            else:
                time.sleep(self.typing_speed)
        
        print()  # New line after typing
    
    def get_conversation_summary(self):
        """Get summary of current conversation"""
        if not self.conversation_memory:
            return "No conversation history yet."
        
        total_interactions = len(self.conversation_memory)
        topics_discussed = set()
        avg_confidence = 0
        
        for interaction in self.conversation_memory:
            if 'intent' in interaction:
                topics_discussed.add(interaction['intent'])
            if 'confidence' in interaction:
                avg_confidence += interaction['confidence']
        
        avg_confidence /= max(1, total_interactions)
        
        summary = f"""
📊 **Conversation Summary**
• Total interactions: {total_interactions}
• Topics discussed: {', '.join(list(topics_discussed)[:5])}
• Average confidence: {avg_confidence:.2f}
• Preferred language: {self.user_profile['preferred_language']}
• Interaction style: {self.user_profile['interaction_style']}
        """
        
        return summary.strip()


# Main execution function
def run_chatbot_system():
    """Main function to run the complete chatbot system"""
    
    # Setup function mappings
    # function_mappings = {
    #     'personal_info': get_personal_info,
    #     'technical_skills': get_technical_skills,
    #     'projects': get_projects,
    #     'experience': get_experience,
    #     'football': get_football_info,
    #     'rugby': get_rugby_info,
    #     'swahili': swahili_translations,
    #     'kenyan_tech': get_kenyan_tech,
    #     'ai_ml': get_ai_ml_info,
    #     'mobile_dev': get_mobile_dev_tips,
    #     'devops': get_devops_insights,
    #     'career_advice': get_career_advice,
    #     'security': get_security_tips,
    #     'university': get_university_advice,
    #     'freelancing': get_freelancing_tips,
    #     'health': get_health_tips,
    #     'time': get_time,
    #     'date': get_date,
    #     'motivational': get_motivational,
    #     'contact': get_contact_info,
    #     'inspiration': get_inspiration
    # }
    
    # # Training mode
    # print("🤖 Initializing Marvin's Ultra-Intelligent Modular Chatbot...")
    
    # chatbot = MarvinModularChatbot(
    #     'marvin_intents.json', 
    #     function_mappings=function_mappings,
    #     typing_speed=0.02
    # )
    
    # try:
    #     # Training phase
    #     print("📚 Training the model...")
    #     chatbot.parse_intents()
    #     chatbot.prepare_data()
    #     chatbot.train_model(batch_size=32, lr=0.001, epochs=150)
    #     chatbot.save_model('marvin_modular_chatbot.pth', 'marvin_modular_dimensions.json')
        
    #     print("🎉 Training completed successfully!")
    #     print("💡 Switch to inference mode for chat interface!")
        
    # except Exception as e:
    #     print(f"❌ Training failed: {e}")
    #     print("Please check your intents.json file and try again.")


if __name__ == "__main__":
    run_chatbot_system()
    
    # Inference mode (uncomment after training)
    print("🤖 Loading Marvin's Intelligent Chatbot...")
    
    function_mappings = {
        'personal_info': get_personal_info,
        'technical_skills': get_technical_skills,
        'projects': get_projects,
        'experience': get_experience,
        'football': get_football_info,
        'rugby': get_rugby_info,
        'swahili': swahili_translations,
        'kenyan_tech': get_kenyan_tech,
        'ai_ml': get_ai_ml_info,
        'mobile_dev': get_mobile_dev_tips,
        'devops': get_devops_insights,
        'career_advice': get_career_advice,
        'security': get_security_tips,
        'university': get_university_advice,
        'freelancing': get_freelancing_tips,
        'health': get_health_tips,
        'time': get_time,
        'date': get_date,
        'motivational': get_motivational,
        'contact': get_contact_info,
        'inspiration': get_inspiration
    }
    
    chatbot = MarvinModularChatbot(
        'marvin_intents.json',
        function_mappings=function_mappings,
        typing_speed=0.02
    )
    
    try:
        chatbot.load_model('marvin_modular_chatbot.pth', 'marvin_modular_dimensions.json')
        
        print("🌟 Welcome to Marvin's Ultra-Intelligent Portfolio Chatbot!")
        print("🧠 Enhanced with modular AI components for better understanding")
        print("💼 Ask about: Technical skills, Projects, Experience, Career advice")
        print("⚽ Sports: Tottenham (COYS!), Rugby background")
        print("🇰🇪 Culture: Swahili, Kenyan tech, African innovation")
        print("🚀 Advanced: Handles long inputs, context awareness, bilingual responses")
        print("⌨️  Type '/quit', '/summary' for conversation summary, or '/help' for guidance")
        print("═" * 85)
        print()
        
        while True:
            try:
                user_input = input('You: ').strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ['/quit', 'quit', 'exit']:
                    print()
                    chatbot.type_text_enhanced("Marvin: Kwaheri! Asante sana for this amazing conversation! 🇰🇪 Feel free to reach out anytime - let's build something incredible together! 🚀✨")
                    break
                
                if user_input.lower() == '/summary':
                    print("Marvin:", chatbot.get_conversation_summary())
                    continue
                
                if user_input.lower() == '/help':
                    help_text = """
    🆘 **Chatbot Help**
    • Ask naturally about my work, projects, or interests
    • I handle both short and long questions intelligently  
    • Try: "Tell me about your React projects in detail"
    • Bilingual: I respond in Swahili if you ask in Swahili
    • Commands: /quit, /summary, /help
                    """
                    print("Marvin:", help_text.strip())
                    continue
                
                # Process message
                response = chatbot.process_message_advanced(user_input)
                print("Marvin: ", end='')
                chatbot.type_text_enhanced(response)
                print()
                
            except KeyboardInterrupt:
                print("\n")
                chatbot.type_text_enhanced("Marvin: Interrupted! Kwaheri and keep coding! 👋")
                break
            except Exception as e:
                print(f"Marvin: Oops! Error: {e} 😅 Let's try that again!")
                
    except FileNotFoundError:
        print("❌ Model files not found. Please run training mode first!")
    except Exception as e:
        print(f"❌ Failed to start chatbot: {e}")
        print("Please check your files and try again!")