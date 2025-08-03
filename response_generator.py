import random
import datetime

class IntelligentResponseGenerator:
    def __init__(self, text_processor, function_mappings=None):
        self.text_processor = text_processor
        self.function_mappings = function_mappings or {}
        self.conversation_context = {
            'previous_topics': [],
            'user_preferences': {},
            'interaction_count': 0,
            'session_topics': set()
        }
    
    def generate_contextual_response(self, intent, input_text, confidence, classification_details=None):
        """Generate intelligent, contextual responses"""
        self.conversation_context['interaction_count'] += 1
        
        # Analyze input comprehensively
        is_swahili, swahili_confidence = self.text_processor.detect_advanced_language(input_text)
        is_technical, tech_categories, tech_score = self.text_processor.detect_technical_context(input_text)
        emotions, is_question, complexity = self.text_processor.detect_emotion_and_intent(input_text)
        entities = self.text_processor.extract_entities(input_text)
        
        # Update session context
        self._update_session_context(intent, entities, tech_categories)
        
        # Handle special cases first
        special_response = self._handle_special_cases(
            intent, input_text, is_swahili, entities, confidence
        )
        if special_response:
            return self._enhance_response(special_response, entities, emotions, is_swahili)
        
        # Handle low confidence predictions
        if confidence < 0.3:
            return self._handle_low_confidence_response(
                input_text, is_swahili, entities, classification_details
            )
        
        # Generate base response
        base_response = self._get_base_response(intent, is_swahili)
        
        # Enhance response with context
        enhanced_response = self._enhance_response(base_response, entities, emotions, is_swahili)
        
        # Add follow-up suggestions for engaged users
        if is_question or confidence > 0.7:
            enhanced_response += self._generate_smart_followups(
                intent, entities, is_swahili, classification_details
            )
        
        # Add conversation continuity
        enhanced_response = self._add_conversation_continuity(enhanced_response, is_swahili)
        
        return enhanced_response
    
    def _update_session_context(self, intent, entities, tech_categories):
        """Update conversation context with new information"""
        # Track topics
        self.conversation_context['previous_topics'].append(intent)
        if len(self.conversation_context['previous_topics']) > 10:
            self.conversation_context['previous_topics'].pop(0)
        
        # Update session topics
        if tech_categories:
            self.conversation_context['session_topics'].update(tech_categories)
        if entities['sports']:
            self.conversation_context['session_topics'].add('sports')
        if entities['locations']:
            self.conversation_context['session_topics'].add('location')
    
    def _handle_special_cases(self, intent, input_text, is_swahili, entities, confidence):
        """Handle special input cases with intelligent responses"""
        text_lower = input_text.lower().strip()
        
        # Handle name-only mentions
        if 'marvin' in text_lower and len(input_text.split()) <= 3:
            if is_swahili:
                return "Habari! Mimi ni Marvin Okongo 👨‍💻 Unataka kujua nini kuhusu mimi? Unaweza kuniuliza kuhusu kazi yangu, miradi, mchezo (COYS!), au chochote kingine!"
            else:
                return "Hey there! I'm Marvin Okongo 👨‍💻 What would you like to know about me? Ask about my work, projects, Tottenham passion (COYS!), rugby background, or anything that interests you!"
        
        # Handle greetings with time context
        if intent == 'greeting':
            return self._generate_contextual_greeting(is_swahili)
        
        # Handle technical questions with specific entities
        if entities['technologies'] and intent in ['technical_skills', 'projects', 'experience']:
            tech = entities['technologies'][0]
            if is_swahili:
                return f"Vizuri! {tech} ni teknolojia nzuri sana! 💻 Nina uzoefu mkubwa na {tech}. Je, unataka kujua jinsi nilivyoitumia katika miradi yangu?"
            else:
                return f"Great question about {tech}! 💻 I have extensive experience with {tech}. Would you like to know about specific projects where I've implemented it, or perhaps the challenges I've solved?"
        
        # Handle sports mentions with passion
        if entities['sports']:
            if any(term in text_lower for term in ['tottenham', 'spurs', 'coys', 'football']):
                return "COYS! ⚽ You've just hit on my biggest passion! Tottenham Hotspur runs through my veins! What aspect interests you - our current squad, club history, memorable matches, or should we discuss our prospects this season? 🤍💙"
            elif 'rugby' in text_lower:
                return "🏉 Rugby shaped who I am today! Playing through high school to nationals taught me teamwork, resilience, and strategic thinking. Want to hear about the positions, Kenya's rugby scene, or how rugby values translate to software development?"
        
        # Handle location-specific queries
        if entities['locations']:
            location = entities['locations'][0]
            if 'kenya' in location or 'nairobi' in location:
                if is_swahili:
                    return f"🇰🇪 Karibu sana! Nairobi ni nyumbani kwangu na napenda sana! Je, unataka kujua kuhusu tech scene hapa Kenya au maisha ya Nairobi?"
                else:
                    return f"🇰🇪 Welcome! {location.title()} is home sweet home! The tech scene here is incredible. Want to know about Kenya's innovation hubs, the startup ecosystem, or life in the Silicon Savannah?"
        
        # Handle complex questions with multiple topics
        if len(text_lower.split()) > 15 and '?' in text_lower:
            return self._handle_complex_question(input_text, is_swahili, entities)
        
        return None
    
    def _generate_contextual_greeting(self, is_swahili):
        """Generate time and context-aware greetings"""
        now = datetime.datetime.now()
        hour = now.hour
        
        if is_swahili:
            if 5 <= hour < 12:
                time_greeting = "Habari za asubuhi"
                activity = "ninaanza siku yangu kwa coding"
            elif 12 <= hour < 17:
                time_greeting = "Habari za mchana"  
                activity = "nina siku nzuri ya development"
            elif 17 <= hour < 22:
                time_greeting = "Habari za jioni"
                activity = "ninaliza siku kwa deployment"
            else:
                time_greeting = "Habari za usiku"
                activity = "ninafanya kazi za usiku"
            
            return f"{time_greeting}! 🌟 Karibu sana kwenye portfolio yangu! Mimi ni Marvin, {activity}. Unaweza kuniuliza chochote kuhusu tech, mchezo, au maisha yangu!"
        
        else:
            if 5 <= hour < 12:
                time_greeting = "Good morning"
                activity = "starting my day with some fresh code"
            elif 12 <= hour < 17:
                time_greeting = "Good afternoon"
                activity = "having a productive development session"
            elif 17 <= hour < 22:
                time_greeting = "Good evening"
                activity = "wrapping up another great coding day"
            else:
                time_greeting = "Good evening"
                activity = "working on some late-night projects"
            
            return f"{time_greeting}! 🌟 Welcome to my digital portfolio! I'm Marvin, currently {activity}. What brings you here today - curious about my tech journey, want to chat about Tottenham, or explore something else?"
    
    def _handle_complex_question(self, input_text, is_swahili, entities):
        """Handle complex, multi-part questions"""
        # Extract key question components
        segments = self.text_processor.segment_long_text(input_text, max_length=20)
        
        if is_swahili:
            response = "Swali zuri na la kina! 🤔 Ninaona umezungumza kuhusu vitu vingi. Hebu nianze na:"
        else:
            response = "That's a comprehensive question! 🤔 I can see you're asking about several things. Let me break this down:"
        
        # Identify main topics in the question
        main_topics = []
        if entities['technologies']:
            main_topics.extend(entities['technologies'][:2])
        if entities['sports']:
            main_topics.extend(['football/rugby'])
        if entities['companies']:
            main_topics.extend(['work experience'])
        
        if main_topics:
            if is_swahili:
                response += f"\n\n🎯 Naona umezungumza kuhusu: {', '.join(main_topics[:3])}"
                response += "\n\nJe, unataka tuanze na moja kati ya hizo? Au nitaje kila kitu kwa ufupi?"
            else:
                response += f"\n\n🎯 I see you're asking about: {', '.join(main_topics[:3])}"
                response += "\n\nWould you like me to dive deep into one of these topics, or give you a quick overview of everything?"
        
        return response
    
    def _handle_low_confidence_response(self, input_text, is_swahili, entities, classification_details):
        """Generate helpful responses for unclear inputs"""
        # Analyze what we could understand
        understood_parts = []
        
        if entities['technologies']:
            understood_parts.append(f"technology ({entities['technologies'][0]})")
        if entities['sports']:
            understood_parts.append(f"sports ({entities['sports'][0]})")
        if entities['locations']:
            understood_parts.append(f"location ({entities['locations'][0]})")
        
        if understood_parts:
            if is_swahili:
                response = f"Samahani, sijaelewa kabisa, lakini naona umezungumza kuhusu {', '.join(understood_parts)}. "
                response += "Je, unaweza kuuliza kwa maneno rahisi zaidi? Au tuongee kuhusu moja ya hizo?"
            else:
                response = f"I'm not entirely sure what you're asking, but I caught that you mentioned {', '.join(understood_parts)}. "
                response += "Could you rephrase that, or would you like to focus on one of those topics?"
        else:
            if is_swahili:
                response = "Samahani, sijaelewa vizuri maneno mengi. 😅 Je, unaweza kuongea kwa maneno rahisi zaidi? "
                response += "Unaweza kuniuliza kuhusu:\n• Kazi na ujuzi wangu\n• Miradi niliyotengeneza\n• Mpira wa miguu (COYS!)\n• Maisha ya Kenya"
            else:
                response = "I'm not quite sure what you're asking about. 😅 Could you try rephrasing that? "
                response += "You can ask me about:\n• My work and technical skills\n• Projects I've built\n• Football passion (COYS!)\n• Life in Kenya\n• Career advice"
        
        return response
    
    def _get_base_response(self, intent, is_swahili):
        """Get base response from function mappings or predefined responses"""
        # Try function mappings first
        if intent in self.function_mappings:
            try:
                response = self.function_mappings[intent]()
                if response:
                    return response
            except Exception as e:
                pass  # Fall back to predefined responses
        
        # Fallback responses for common intents
        fallback_responses = {
            'greeting': [
                "Hello! Welcome to my portfolio! I'm Marvin, ready to share my tech journey with you!",
                "Hey there! I'm Marvin from Nairobi, passionate about fullstack development and football!"
            ],
            'personal_info': [
                "I'm Marvin Okongo, a fullstack developer from Nairobi with 4+ years of experience building amazing digital solutions!",
                "Hey! I'm Marvin - developer by day, Spurs fan always, and tech enthusiast who loves solving real-world problems!"
            ],
            'technical_skills': [
                "My tech stack includes React, Python, Node.js, PHP, and more! I love both frontend creativity and backend logic!",
                "I work with modern technologies - React/Vue frontends, Python/Node backends, and cloud infrastructure!"
            ],
            'football': [
                "COYS! Tottenham Hotspur is my life! Been supporting Spurs through thick and thin - the passion never dies!",
                "Come On You Spurs! There's nothing quite like the feeling of supporting Tottenham - it's pure passion!"
            ],
            'thanks': [
                "You're very welcome! Happy to help and share knowledge!",
                "Karibu sana! It's my pleasure to assist and connect with you!"
            ],
            'goodbye': [
                "Kwaheri! Thanks for visiting my portfolio - feel free to reach out anytime!",
                "Farewell! Keep coding and stay awesome! COYS!"
            ]
        }
        
        if intent in fallback_responses:
            response = random.choice(fallback_responses[intent])
            
            # Translate to Swahili if needed
            if is_swahili and intent in ['thanks', 'goodbye']:
                swahili_translations = {
                    'thanks': "Karibu sana! Nimefurahi kukusaidia! 🙏",
                    'goodbye': "Kwaheri! Asante kwa kutembelea portfolio yangu! 👋"
                }
                return swahili_translations.get(intent, response)
            
            return response
        
        # Ultimate fallback
        if is_swahili:
            return "Asante kwa kuniuliza! Je, kuna kitu kingine unachotaka kujua?"
        else:
            return "Thanks for asking! Is there anything else you'd like to know about my journey?"
    
    def _enhance_response(self, response, entities, emotions, is_swahili):
        """Enhance response with emojis, formatting, and personality"""
        if not response:
            return response
        
        # Add emotion-based enhancements
        if 'excited' in emotions:
            response = "🚀 " + response
        elif 'curious' in emotions:
            response = "🤔 " + response
        elif 'positive' in emotions:
            response = "😊 " + response
        
        # Add entity-based emojis and context
        if entities['technologies']:
            tech_mentioned = entities['technologies'][0]
            if not any(emoji in response for emoji in ['💻', '🔧', '⚡']):
                response = "💻 " + response
            
            # Add tech-specific context
            if tech_mentioned in ['react', 'javascript', 'frontend']:
                response += f"\n\n🎨 {tech_mentioned.title()} is fantastic for creating engaging user experiences!"
            elif tech_mentioned in ['python', 'django', 'backend']:
                response += f"\n\n⚙️ {tech_mentioned.title()} powers robust backend systems beautifully!"
        
        if entities['sports']:
            sport = entities['sports'][0]
            if 'tottenham' in sport.lower() or 'football' in sport.lower():
                if 'COYS' not in response:
                    response += " COYS! 🤍"
                if '⚽' not in response:
                    response = "⚽ " + response
            elif 'rugby' in sport.lower():
                if '🏉' not in response:
                    response = "🏉 " + response
        
        if entities['locations']:
            location = entities['locations'][0]
            if 'kenya' in location.lower() or 'nairobi' in location.lower():
                if '🇰🇪' not in response:
                    response = "🇰🇪 " + response
        
        # Add conversation freshness
        if self.conversation_context['interaction_count'] > 5:
            appreciation_phrases = [
                "\n\nThanks for the engaging conversation!",
                "\n\nI'm enjoying our chat!",
                "\n\nGreat questions you're asking!"
            ]
            if random.random() < 0.3:  # 30% chance
                if is_swahili:
                    response += "\n\nAsante kwa mazungumzo mazuri!"
                else:
                    response += random.choice(appreciation_phrases)
        
        return response
    
    def _generate_smart_followups(self, intent, entities, is_swahili, classification_details):
        """Generate intelligent follow-up suggestions"""
        followups = []
        
        # Intent-specific followups
        intent_followups = {
            'technical_skills': {
                'en': [
                    "\n\n💡 Want specifics? Ask about 'React projects', 'Python backends', 'mobile development', or 'DevOps experience'!",
                    "\n\n🔍 Curious about implementation? Try 'show me your code', 'deployment strategies', or 'API design approaches'!"
                ],
                'sw': [
                    "\n\n💡 Unataka maelezo zaidi? Uliza kuhusu 'miradi ya React', 'Python backends', au 'mobile development'!",
                    "\n\n🔍 Una shauku ya kujua zaidi? Jaribu 'onyesha code yako' au 'jinsi unavyodeploy'!"
                ]
            },
            'projects': {
                'en': [
                    "\n\n🚀 Interested in details? Ask about 'Pika na Power features', 'GIS website architecture', or 'real-time implementations'!",
                    "\n\n⚡ Want to dive deeper? Try 'project challenges', 'technology choices', or 'user feedback'!"
                ],
                'sw': [
                    "\n\n🚀 Unavutwa na maelezo? Uliza kuhusu 'features za Pika na Power' au 'architecture ya GIS website'!",
                    "\n\n⚡ Unataka kujua zaidi? Jaribu 'changamoto za miradi' au 'jinsi nilivyochagua teknolojia'!"
                ]
            },
            'football': {
                'en': [
                    "\n\n⚽ COYS! Want more Spurs talk? Ask about 'current squad', 'club history', 'favorite memories', or 'transfer thoughts'!",
                    "\n\n🏆 Love football chat? Try 'Premier League predictions', 'tactics discussion', or 'Spurs vs Arsenal'!"
                ],
                'sw': [
                    "\n\n⚽ COYS! Unataka mazungumzo zaidi kuhusu Spurs? Uliza kuhusu 'timu ya sasa' au 'historia ya club'!",
                    "\n\n🏆 Unapenda mazungumzo ya mpira? Jaribu 'ubashiri wa Premier League' au 'Spurs dhidi ya Arsenal'!"
                ]
            }
        }
        
        # Entity-specific followups
        if entities['technologies']:
            tech = entities['technologies'][0]
            if is_swahili:
                followups.append(f"\n\n🛠️ Unataka kujua zaidi kuhusu {tech}? Uliza kuhusu miradi niliyoitengeneza nayo!")
            else:
                followups.append(f"\n\n🛠️ Curious about my {tech} experience? Ask about specific projects or challenges I've solved with it!")
        
        # Classification confidence-based followups
        if classification_details:
            # If multiple methods agreed, suggest related topics
            methods_results = classification_details
            if len(set(r['intent'] for r in methods_results.values())) == 1:  # All methods agreed
                if is_swahili:
                    followups.append("\n\n🎯 Naona tumeongea vizuri kuhusu hili! Je, kuna kitu kingine kinachohusiana?")
                else:
                    followups.append("\n\n🎯 We're really in sync on this topic! Anything related you'd like to explore?")
        
        # Select appropriate followup
        lang_key = 'sw' if is_swahili else 'en'
        
        if intent in intent_followups:
            followups.extend(intent_followups[intent][lang_key])
        
        # Return random followup or empty string
        return random.choice(followups) if followups else ""
    
    def _add_conversation_continuity(self, response, is_swahili):
        """Add elements that maintain conversation flow"""
        # Track topics for continuity
        recent_topics = self.conversation_context['previous_topics'][-3:]
        
        # Add topic bridging for returning topics
        if len(recent_topics) > 1 and recent_topics[-1] == recent_topics[-3]:
            if is_swahili:
                bridge_phrases = [
                    "Kama tulivyozungumza kabla...",
                    "Kurudi kwenye mada hiyo...",
                    "Kuendelea na mazungumzo yetu..."
                ]
            else:
                bridge_phrases = [
                    "Building on our earlier conversation...",
                    "Returning to that topic...",
                    "Continuing our discussion..."
                ]
            
            if random.random() < 0.4:  # 40% chance
                response = random.choice(bridge_phrases) + " " + response
        
        # Add encouraging conversation continuers
        if self.conversation_context['interaction_count'] % 7 == 0:  # Every 7th interaction
            if is_swahili:
                encouragers = [
                    "\n\nNafurahi sana na mazungumzo yetu!",
                    "\n\nMaswali yako ni mazuri sana!",
                    "\n\nTuendelee kuzungumza!"
                ]
            else:
                encouragers = [
                    "\n\nI'm really enjoying our conversation!",
                    "\n\nYou're asking great questions!",
                    "\n\nLet's keep this going!"
                ]
            
            response += random.choice(encouragers)
        
        return response