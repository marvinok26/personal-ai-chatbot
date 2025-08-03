"""
marvin_functions.py
Comprehensive response functions for Marvin's Portfolio Chatbot
Contains all the intelligent response functions with detailed content
"""

import random
import datetime

def get_personal_info():
    """Personal introduction with time context"""
    current_hour = datetime.datetime.now().hour
    time_context = ""
    
    if 5 <= current_hour < 12:
        time_context = "Starting my day with some coding! ☀️ "
    elif 12 <= current_hour < 17:
        time_context = "Having a productive afternoon! 🌤️ "
    elif 17 <= current_hour < 22:
        time_context = "Wrapping up another great day of development! 🌆 "
    else:
        time_context = "Working late as always! 🌙 "
    
    responses = [
        f"{time_context}I'm Marvin Okongo, a passionate Fullstack Developer from the beautiful city of Nairobi, Kenya 🇰🇪 With 4+ years of hands-on experience, I specialize in crafting digital solutions that make a real impact. From React frontends to Python backends, I love the entire development journey!",
        
        f"Hey there! {time_context}I'm Marvin - a tech enthusiast who believes code should solve real-world problems. Currently building amazing things at Pay serve Limited, where we're revolutionizing property management with cutting-edge web technologies. When I'm not coding, you'll find me cheering COYS or reminiscing about my rugby nationals days! 🏉⚽",
        
        f"{time_context}Meet Marvin Okongo - your friendly neighborhood fullstack developer! 👨‍💻 Born and raised in Nairobi, I've been turning ideas into digital reality for 4+ years. My journey spans from startup environments to enterprise solutions, always with a focus on clean code and user-centric design. Plus, I speak fluent Swahili and English!",
        
        f"Jambo! {time_context}I'm Marvin, a Kenyan developer who's passionate about the intersection of technology and human needs. My expertise covers the full stack - React, Node.js, Python, PHP, and more. I've had the privilege of working on everything from Kenya Power's digital campaigns to complex property management platforms. Always ready to discuss tech, football, or the amazing Kenyan tech ecosystem!"
    ]
    return random.choice(responses)

def get_technical_skills():
    """Technical skills with detailed explanations"""
    skill_categories = [
        {
            'title': 'Frontend Mastery',
            'content': "My frontend arsenal includes React (my favorite!), React Native for mobile, Vue.js, Angular, and TypeScript. I'm particularly skilled with Next.js for SSR/SSG applications and love creating smooth user experiences with Tailwind CSS and modern CSS techniques. I believe great UX starts with clean, semantic code! ✨"
        },
        {
            'title': 'Backend Excellence', 
            'content': "Backend-wise, I'm proficient in Python (FastAPI, Django, Flask), Node.js (Express, Fastify), PHP (Laravel), and Go. I design scalable APIs with proper authentication, rate limiting, and comprehensive error handling. My philosophy: robust backends enable beautiful frontends! 🚀"
        },
        {
            'title': 'Database Architecture',
            'content': "I work confidently with both SQL (MySQL, PostgreSQL) and NoSQL (MongoDB, Redis) databases. From designing normalized schemas to implementing efficient indexing strategies, I ensure data integrity while optimizing for performance. Redis is my go-to for caching and session management! 💾"
        },
        {
            'title': 'DevOps & Infrastructure',
            'content': "My DevOps toolkit includes Docker for containerization, Jenkins for CI/CD pipelines, NGINX for reverse proxying, and AWS for cloud infrastructure. I believe in Infrastructure as Code and automated deployments that eliminate 'it works on my machine' syndrome! ⚙️"
        },
        {
            'title': 'Mobile Development',
            'content': "Cross-platform mobile development is exciting! I build apps with React Native and Flutter, ensuring great performance on both iOS and Android. From navigation to state management to native module integration - I love bringing mobile ideas to life! 📱"
        }
    ]
    
    category = random.choice(skill_categories)
    return f"**{category['title']}** 🎯\n\n{category['content']}"

def get_projects():
    """Detailed project showcases"""
    project_details = [
        {
            'name': 'Pika na Power - Kenya Power Digital Campaign',
            'tech': 'Laravel, Filament, Vue.js, MySQL, CSS Animations',
            'description': "🔌 Built this comprehensive web platform for Kenya Power's electric cooking initiative using Laravel and Filament admin panel. Implemented smooth CSS animations, mobile-responsive design, and SEO optimization. The site promotes sustainable cooking practices across Kenya with engaging content and interactive features!",
            'impact': "Helping Kenya transition to cleaner cooking methods while showcasing modern web development practices."
        },
        {
            'name': 'GIS Company Website - Realplan Consultants',
            'tech': 'React, Next.js, TypeScript, Node.js, Express, MongoDB, Redux',
            'description': "🗺️ Designed and developed a full-stack website for a leading GIS and planning consultancy. Features include static site generation with Next.js for blazing-fast performance, Redux for complex state management, and a robust Node.js backend. Currently developing the React Native mobile companion!",
            'impact': "Modernizing how GIS companies present their services and manage client interactions online."
        },
        {
            'name': 'Property Management Platform - Pay serve Limited',
            'tech': 'React, Node.js, MongoDB, WebSockets, Docker, Microservices',
            'description': "🏢 Leading development of a cutting-edge hybrid property management platform with real-time updates via WebSockets. Built with microservices architecture, containerized with Docker, and deployed with proper CI/CD pipelines. Features include tenant management, payment tracking, and maintenance workflows.",
            'impact': "Revolutionizing property management in Kenya with modern, efficient digital solutions."
        },
        {
            'name': 'Crypto Landing Page - Animation Showcase',
            'tech': 'HTML5, CSS3, JavaScript, Advanced Animations',
            'description': "💰 Created a visually stunning, animation-rich landing page for cryptocurrency projects. Features advanced CSS transitions, mobile-first responsive design, and optimized performance. This project served as my playground for experimenting with cutting-edge web animation techniques!",
            'impact': "Demonstrating the power of modern CSS and the importance of engaging visual design."
        }
    ]
    
    project = random.choice(project_details)
    return f"**{project['name']}** 🚀\n\n**Tech Stack:** {project['tech']}\n\n{project['description']}\n\n**Impact:** {project['impact']}"

def get_experience():
    """Professional experience with achievements"""
    experiences = [
        {
            'company': 'Pay serve Limited',
            'period': 'April 2024 - Present',
            'role': 'Software Developer',
            'description': "🏢 Currently leading development of revolutionary property management platforms using React, Node.js, and microservices architecture. I've implemented real-time features with WebSockets, set up robust CI/CD pipelines with Jenkins, and mentored junior developers. Every day brings new challenges in scaling our solutions for Kenya's growing real estate market!",
            'achievements': "Built containerized microservices, improved deployment efficiency by 60%, and delivered features that serve thousands of users daily."
        },
        {
            'company': 'Belva Digital',
            'period': 'February 2023 - March 2024',
            'role': 'Software Developer',
            'description': "💼 Developed comprehensive fullstack commercial tools using React, Laravel, and MySQL. Implemented real-time notifications and presence tracking with Redis and WebSockets. This role taught me the importance of scalable architecture and how to balance performance with user experience.",
            'achievements': "Enhanced system interactivity, deployed with Docker and NGINX, and contributed to a 40% improvement in user engagement metrics."
        },
        {
            'company': 'Deveint Limited',
            'period': 'May 2022 - December 2022',
            'role': 'Software Developer (Remote)',
            'description': "🌐 Designed Python FastAPI backends for mobile applications and created beautiful WordPress websites with custom Figma mockups. This remote role strengthened my communication skills and taught me to excel in distributed teams while maintaining high code quality standards.",
            'achievements': "Delivered secure background processing systems and maintained 99.9% uptime for client applications."
        },
        {
            'company': 'Soft IQ Technologies Ltd',
            'period': 'July 2021 - March 2022',
            'role': 'Software Developer Intern',
            'description': "🌱 My journey began here! Built logistics dashboards with React and Python FastAPI, implemented JWT authentication, and integrated Microsoft Dynamics 365 with custom web applications. This internship ignited my passion for fullstack development and taught me the fundamentals I still use today.",
            'achievements': "Successfully transitioned from intern to full developer, mastered Git workflows, and deployed production applications."
        }
    ]
    
    experience = random.choice(experiences)
    return f"**{experience['company']}** ({experience['period']}) 📍\n**Role:** {experience['role']}\n\n{experience['description']}\n\n**Key Achievements:** {experience['achievements']}"

def get_football_info():
    """Tottenham passion with detailed insights"""
    spurs_content = [
        {
            'topic': 'Club Passion',
            'content': "COYS! ⚽ Tottenham Hotspur isn't just a football club for me - it's a way of life! Since I was young, I've been captivated by our beautiful, attacking style of play and the 'To Dare Is To Do' mentality that perfectly mirrors my approach to software development. There's nothing quite like the atmosphere at the new stadium in North London! 🤍💙"
        },
        {
            'topic': 'Legendary Players',
            'content': "Spurs legends hold a special place in my heart! 🌟 Harry Kane (though now at Bayern, forever a legend), Son Heung-min's incredible work ethic, Glenn Hoddle's vision, Bill Nicholson's legacy, and Ledley King's elegance. Each taught me something different - dedication, creativity, leadership, and grace under pressure. These qualities translate beautifully into coding!"
        },
        {
            'topic': 'Historic Moments',
            'content': "Our history is incredible! 🏆 We were the first British club to win a UEFA competition (1972 UEFA Cup), achieved the legendary Double in 1961, and have always been innovators. Just like in tech, Tottenham has always dared to be different, pushing boundaries and challenging the status quo. That pioneering spirit resonates with my development philosophy!"
        },
        {
            'topic': 'Current Squad',
            'content': "The current squad excites me! 🚀 Son Heung-min's consistency, James Maddison's creativity, Cristian Romero's defensive prowess, and our young talents coming through. Watching them develop reminds me of nurturing junior developers - patience, guidance, and trust in the process. We're always fighting for Champions League spots and dreaming of silverware!"
        },
        {
            'topic': 'Matchday Emotions',
            'content': "Being a Spurs fan teaches you resilience! 😅 The emotional rollercoaster of supporting Tottenham has prepared me for the ups and downs of software development. Whether it's debugging complex code or watching us throw away a 2-goal lead, perseverance and optimism are essential. Every setback is a setup for a comeback! COYS!"
        }
    ]
    
    content = random.choice(spurs_content)
    return f"**{content['topic']}** ⚽\n\n{content['content']}"

def get_rugby_info():
    """Rugby background and lessons learned"""
    rugby_experiences = [
        {
            'aspect': 'High School Journey',
            'content': "🏉 Rugby shaped who I am today! Playing through high school and reaching nationals taught me invaluable lessons about teamwork, strategy, and resilience. The physicality of rugby mirrors the mental toughness needed in software development - you get knocked down, you get back up, and you keep pushing forward!"
        },
        {
            'aspect': 'Positions & Strategy',
            'content': "Understanding rugby positions is like architecting software systems! 🧠 Forwards (1-8) are like backend developers - doing the heavy lifting in scrums and lineouts. Backs (9-15) are like frontend developers - handling speed, agility, and user-facing execution. Both need perfect coordination to succeed!"
        },
        {
            'aspect': 'Kenya Rugby Pride',
            'content': "Kenya Sevens (Shujaa) represents us on the world stage! 🇰🇪 We've competed in World Rugby Sevens Series and Olympics, showing that Kenya isn't just about long-distance running. The speed and skill of sevens rugby reflects the agility and innovation of Kenya's growing tech scene!"
        },
        {
            'aspect': 'Values Translation',
            'content': "Rugby's core values - respect, integrity, passion, solidarity, and discipline - directly apply to software development! 💪 Respect for teammates (code reviews), integrity in documentation, passion for problem-solving, solidarity in team projects, and discipline in following best practices. Rugby made me a better developer!"
        },
        {
            'aspect': 'Local Rugby Scene',
            'content': "Kenyan rugby clubs like KCB RFC, Kabras Sugar, and Strathmore Leos maintain high standards just like our tech companies! 🏆 The dedication, training, and teamwork required in rugby perfectly parallel the commitment needed to excel in software development. Both require continuous learning and adaptation!"
        }
    ]
    
    experience = random.choice(rugby_experiences)
    return f"**{experience['aspect']}** 🏉\n\n{experience['content']}"

def swahili_translations():
    """Comprehensive Swahili lessons"""
    swahili_lessons = [
        {
            'category': 'Daily Greetings',
            'content': "**Jambo!** (Hello!) - **Sijambo!** (I'm fine!) 👋\n**Habari za asubuhi?** (How's your morning?) - **Nzuri sana!** (Very good!)\n**Mambo?** (What's up?) - **Poa!** (Cool!) - **Sawa sawa!** (Alright!)"
        },
        {
            'category': 'Tech Vocabulary',
            'content': "Tech terms in Swahili: 💻\n**Kupanga** (to program) - **Kompyuta** (computer)\n**Mtandao** (network/internet) - **Programu** (software)\n**Simu** (phone) - **Tovuti** (website)\n**Teknolojia** (technology)"
        },
        {
            'category': 'Professional Phrases',
            'content': "Business Swahili: 💼\n**Tunaweza kufanya kazi pamoja** (We can work together)\n**Nina ujuzi wa teknolojia** (I have technology skills)\n**Naendesha biashara** (I run a business)\n**Nimesoma Kompyuta** (I studied Computer Science)"
        },
        {
            'category': 'Cultural Expressions',
            'content': "Kenyan expressions: 🇰🇪\n**Harambee!** (Let's pull together!) - our national motto\n**Hakuna matata** (No worries) - made famous globally!\n**Pole sana** (Very sorry/sympathetic)\n**Furahia!** (Enjoy!) - **Karibuni!** (Welcome all!)"
        },
        {
            'category': 'Gratitude & Farewells',
            'content': "Polite Swahili: 🙏\n**Asante sana kwa kutembelea!** (Thank you very much for visiting!)\n**Karibu tena!** (Welcome again!)\n**Kwaheri, tutaonana hivi karibuni!** (Goodbye, see you soon!)\n**Mungu akubariki!** (God bless you!)"
        }
    ]
    
    lesson = random.choice(swahili_lessons)
    return f"**{lesson['category']}** 🗣️\n\n{lesson['content']}"

def get_kenyan_tech():
    """Kenya's tech ecosystem insights"""
    tech_insights = [
        {
            'topic': 'Innovation Hubs',
            'content': "Kenya's tech ecosystem is thriving! 🚀 iHub Nairobi is the heart of our innovation, while Nairobi Garage, @iLabAfrica at Strathmore University, and USIU-Africa's Chandaria Center drive cutting-edge research. These spaces foster collaboration between developers, entrepreneurs, and investors, creating solutions for Africa and beyond!"
        },
        {
            'topic': 'Fintech Leadership',
            'content': "M-Pesa revolutionized mobile money globally, and Kenya continues leading fintech innovation! 💳 Safaricom's ecosystem, combined with banks like Equity Bank and KCB's digital platforms, has created a cashless society. As a developer, I'm excited about building on these platforms and creating new financial solutions for Africa!"
        },
        {
            'topic': 'Government Initiatives',
            'content': "Digital Kenya is transforming public services! 🏛️ From Huduma Centers to eCitizen platforms, the government is digitizing everything. Konza Technopolis (our Silicon Savannah) aims to be Africa's premier technology hub. These initiatives create massive opportunities for developers like me to contribute to national development!"
        },
        {
            'topic': 'Startup Ecosystem',
            'content': "Kenyan startups are solving real African problems! 🌍 Companies like Twiga Foods (agriculture supply chain), Sendy (logistics), Kopo Kopo (payments), and Tala (financial inclusion) show how technology can drive social impact. The ecosystem supports innovation with funding, mentorship, and a collaborative spirit!"
        },
        {
            'topic': 'Regional Influence',
            'content': "Kenya is East Africa's tech gateway! 🌟 Our developers work across the region - from Rwanda's digital transformation to Tanzania's mobile solutions and Uganda's growing startup scene. The EAC integration creates opportunities for cross-border digital solutions. It's exciting to be part of this regional tech renaissance!"
        }
    ]
    
    insight = random.choice(tech_insights)
    return f"**{insight['topic']}** 🇰🇪\n\n{insight['content']}"

def get_ai_ml_info():
    """AI and Machine Learning expertise"""
    ai_topics = [
        {
            'area': 'Practical AI Integration',
            'content': "I leverage AI in real projects! 🤖 From integrating OpenAI APIs for intelligent chatbots (like this one!) to implementing recommendation systems and automated content generation. The key is understanding when AI adds value vs when traditional programming suffices. I'm particularly interested in AI-powered code assistance and automated testing!"
        },
        {
            'area': 'Machine Learning Fundamentals',
            'content': "ML is fascinating! 📊 I work with supervised learning for prediction tasks, unsupervised learning for pattern discovery, and reinforcement learning for optimization problems. My Python ML stack includes pandas for data manipulation, scikit-learn for algorithms, matplotlib for visualization, and TensorFlow for deep learning experiments!"
        },
        {
            'area': 'LLM Development',
            'content': "Large Language Models are game-changers! 💬 I build LLM-powered applications using prompt engineering techniques, fine-tuning for specific domains, and creating intelligent conversational interfaces. The trick is crafting effective prompts and managing context windows while ensuring responsible AI usage!"
        },
        {
            'area': 'AI in African Context',
            'content': "AI can solve uniquely African challenges! 🌍 From language models that understand Swahili and local languages to agricultural prediction systems and healthcare diagnostics for rural areas. I'm excited about building AI solutions that respect cultural context and address real needs across the continent!"
        },
        {
            'area': 'Future of Development',
            'content': "AI is transforming software development! ⚡ Tools like GitHub Copilot accelerate coding, automated testing catches bugs earlier, and AI-powered code reviews improve quality. But human creativity, problem-solving, and ethical judgment remain irreplaceable. The future is human-AI collaboration!"
        }
    ]
    
    topic = random.choice(ai_topics)
    return f"**{topic['area']}** 🤖\n\n{topic['content']}"

def get_mobile_dev_tips():
    """Mobile development insights"""
    mobile_insights = [
        {
            'framework': 'React Native Excellence',
            'content': "React Native is my mobile superpower! ⚡ The 'learn once, write anywhere' philosophy means my JavaScript skills translate beautifully to mobile. I love how I can share business logic between platforms while still accessing native features. Performance optimization with Hermes engine and proper state management with Redux make apps feel truly native!"
        },
        {
            'framework': 'Flutter Mastery',
            'content': "Flutter's widget-based architecture is elegant! 🎨 Dart language is surprisingly pleasant to work with, and the hot reload feature speeds up development significantly. Flutter's rendering engine ensures consistent UI across platforms. The growing ecosystem and Google's backing make it a solid choice for beautiful, performant apps!"
        },
        {
            'framework': 'Mobile Optimization',
            'content': "Mobile optimization is crucial! 📱 I focus on offline storage with SQLite or AsyncStorage, efficient image handling with lazy loading, and smooth animations with native drivers. Push notifications, deep linking, and proper error handling are essential for production apps. Battery usage and memory management can't be afterthoughts!"
        },
        {
            'framework': 'Testing & Deployment',
            'content': "Mobile testing requires strategy! 🧪 I use React Native Testing Library and Jest for unit tests, Detox for E2E testing, and proper device testing across iOS and Android. App Store Connect and Google Play Console have specific requirements - plan for review processes, metadata optimization, and staged rollouts!"
        },
        {
            'framework': 'African Mobile Context',
            'content': "Mobile-first is reality in Africa! 🌍 I design for low-bandwidth environments, offline functionality, and diverse device capabilities. Progressive web apps (PWAs) can bridge the gap between web and native. Understanding local payment systems, languages, and user behaviors is crucial for successful African mobile apps!"
        }
    ]
    
    insight = random.choice(mobile_insights)
    return f"**{insight['framework']}** 📱\n\n{insight['content']}"

def get_devops_insights():
    """DevOps and infrastructure expertise"""
    devops_areas = [
        {
            'domain': 'Containerization Magic',
            'content': "Docker transformed my deployment workflow! 🐳 Container orchestration eliminates 'works on my machine' syndrome completely. I create multi-stage builds for optimized images, use docker-compose for local development, and implement proper secrets management. Kubernetes takes this further with automatic scaling and self-healing applications!"
        },
        {
            'domain': 'CI/CD Pipeline Mastery',
            'content': "Automated pipelines are development superpowers! 🚀 Jenkins, GitHub Actions, and GitLab CI help me catch bugs early and deploy with confidence. I implement automated testing, code quality checks, security scans, and staged deployments. The goal: from commit to production with zero manual intervention and full traceability!"
        },
        {
            'domain': 'Infrastructure as Code',
            'content': "IaC brings sanity to infrastructure management! ⚙️ Terraform lets me version control my infrastructure, while Ansible handles configuration management. CloudFormation for AWS or ARM templates for Azure ensure reproducible environments. No more snowflake servers or manual configuration drift!"
        },
        {
            'domain': 'Monitoring & Observability',
            'content': "You can't fix what you can't see! 👁️ I implement comprehensive logging with ELK stack (Elasticsearch, Logstash, Kibana), monitoring with Prometheus and Grafana, and distributed tracing for microservices. Proper alerting prevents 3 AM emergency calls and helps maintain happy users!"
        },
        {
            'domain': 'Security Integration',
            'content': "DevSecOps makes security everyone's responsibility! 🔒 I integrate security scanning into CI/CD pipelines, implement secrets management with HashiCorp Vault, use container scanning tools, and follow the principle of least privilege. Security shouldn't be a gateway but a continuous process throughout development!"
        }
    ]
    
    area = random.choice(devops_areas)
    return f"**{area['domain']}** ⚙️\n\n{area['content']}"

def get_career_advice():
    """Career guidance for developers"""
    advice_categories = [
        {
            'stage': 'Getting Started',
            'content': "Start with fundamentals and be consistent! 🌱 Pick one language (I recommend Python or JavaScript) and master it deeply before jumping to frameworks. Build projects that solve real problems - even simple ones teach valuable lessons. Create a GitHub portfolio, contribute to open source, and don't be afraid to ask questions. The tech community is incredibly supportive!"
        },
        {
            'stage': 'Skill Development',
            'content': "Balance depth with breadth strategically! 📚 Become expert in your core stack, but understand the full development ecosystem. Learn about databases, version control, testing, and deployment early. Soft skills matter enormously - communication, teamwork, and problem-solving abilities often determine career success more than pure technical knowledge!"
        },
        {
            'stage': 'Building Portfolio',
            'content': "Your GitHub is your resume! 💼 Build diverse projects that showcase different skills - a fullstack web app, a mobile application, some automation scripts. Include good documentation, clean code, and live demos. Quality over quantity always. One well-crafted project beats ten half-finished repositories!"
        },
        {
            'stage': 'Networking & Growth',
            'content': "Community involvement accelerates career growth! 🤝 Attend tech meetups (Nairobi has amazing ones!), join online communities, write technical blog posts, and mentor newcomers. Teaching others reinforces your own learning. Don't just consume knowledge - contribute back to the ecosystem that helped you grow!"
        },
        {
            'stage': 'Continuous Learning',
            'content': "Technology evolves rapidly - embrace lifelong learning! 🔄 Follow industry leaders, subscribe to quality newsletters, take online courses, and experiment with new technologies. But avoid shiny object syndrome - master current tools while staying aware of emerging trends. Adaptability is your greatest asset in tech!"
        }
    ]
    
    advice = random.choice(advice_categories)
    return f"**{advice['stage']}** 🎯\n\n{advice['content']}"

def get_security_tips():
    """Security best practices"""
    security_topics = [
        {
            'area': 'Web Application Security',
            'content': "Security is non-negotiable! 🔐 I follow OWASP Top 10 religiously - preventing SQL injection with parameterized queries, stopping XSS with proper input validation and output encoding, implementing robust authentication with JWT tokens, and using HTTPS everywhere. Regular security audits and dependency updates are essential maintenance tasks!"
        },
        {
            'area': 'Secure Coding Practices',
            'content': "Secure code starts with good habits! 🛡️ I validate all inputs, sanitize outputs, implement proper error handling without information leakage, and follow the principle of least privilege. Environment variables protect sensitive data, and I never commit secrets to version control. Code reviews include security considerations!"
        },
        {
            'area': 'Authentication & Authorization',
            'content': "Identity management requires careful implementation! 👤 I use proven libraries for authentication, implement multi-factor authentication where appropriate, and design role-based access control systems. Password hashing with bcrypt, secure session management, and proper logout functionality are fundamental requirements!"
        },
        {
            'area': 'Infrastructure Security',
            'content': "Infrastructure security is foundational! 🏗️ I configure firewalls properly, use VPNs for remote access, implement network segmentation, and maintain updated systems with security patches. Container security with vulnerability scanning, secrets management, and minimal attack surfaces are DevSecOps priorities!"
        },
        {
            'area': 'Data Protection',
            'content': "Data protection builds user trust! 📊 I implement encryption at rest and in transit, follow GDPR principles for user privacy, maintain audit logs for compliance, and design secure backup and recovery procedures. Data minimization and user consent mechanisms are built into application architecture from day one!"
        }
    ]
    
    topic = random.choice(security_topics)
    return f"**{topic['area']}** 🔒\n\n{topic['content']}"

def get_university_advice():
    """University and education insights"""
    university_insights = [
        {
            'aspect': 'Academic Foundation',
            'content': "Business Information Technology at TU-K was perfect preparation! 🎓 Combining technical skills with business acumen creates well-rounded developers who understand both code and commerce. The program taught me to think systematically about technology solutions while considering real-world business constraints and user needs!"
        },
        {
            'aspect': 'Practical Learning',
            'content': "University theory needs practical application! 💡 Don't just study algorithms - implement them! Build projects beyond assignments, join coding clubs, participate in hackathons, and seek internships early. The gap between academic learning and industry practice shrinks with hands-on experience and real-world problem solving!"
        },
        {
            'aspect': 'Industry Connections',
            'content': "TU-K's industry connections are valuable! 🌐 Attend guest lectures, join alumni networks, and participate in industry partnerships. Many successful developers and entrepreneurs have walked these halls - learn from their experiences and build relationships that last beyond graduation. Networking often opens unexpected opportunities!"
        },
        {
            'aspect': 'Research & Innovation',
            'content': "University research develops critical thinking! 🔬 Engage with faculty research projects, consider pursuing thesis topics in emerging technologies, and participate in innovation competitions. The analytical and research skills developed in academia translate beautifully to troubleshooting complex development challenges!"
        },
        {
            'aspect': 'Work-Study Balance',
            'content': "Balance academics with practical experience! ⚖️ I worked part-time and pursued internships while studying - this real-world exposure complemented classroom learning perfectly. Time management, project prioritization, and stakeholder communication skills developed during university serve me daily in professional development roles!"
        }
    ]
    
    insight = random.choice(university_insights)
    return f"**{insight['aspect']}** 🎓\n\n{insight['content']}"

def get_freelancing_tips():
    """Freelancing wisdom and business advice"""
    freelancing_wisdom = [
        {
            'stage': 'Getting Started',
            'content': "Freelancing requires business skills beyond coding! 💼 Start with clear contracts defining scope, timeline, payment terms, and revision limits. Underpromise and overdeliver initially to build reputation. Set boundaries early - scope creep kills profitability. Your time has value, and professional clients understand this!"
        },
        {
            'stage': 'Pricing Strategy',
            'content': "Pricing is psychology, not just math! 💰 Research market rates but don't undervalue yourself. Factor in taxes, healthcare, equipment, and business overhead. Value-based pricing often works better than hourly rates for experienced developers. Remember: cheap clients often demand the most time and energy!"
        },
        {
            'stage': 'Client Management',
            'content': "Communication builds lasting client relationships! 📞 Provide regular progress updates, document decisions clearly, respond professionally to feedback, and educate clients about technical constraints. Great clients become referral sources and long-term partners. Difficult clients teach valuable boundary-setting lessons!"
        },
        {
            'stage': 'Portfolio Development',
            'content': "Your portfolio tells your professional story! 📁 Showcase diverse projects with case studies explaining challenges, solutions, and results. Include client testimonials, live demo links, and clean code samples. Quality presentations often matter more than technical complexity. Tell stories, not just specifications!"
        },
        {
            'stage': 'Business Growth',
            'content': "Scale strategically from freelancer to agency! 📈 Build systems for project management, client onboarding, and quality assurance. Consider partnerships with designers, marketers, or other developers. Passive income through digital products or courses can supplement client work. Plan for sustainable growth, not just busy-ness!"
        }
    ]
    
    wisdom = random.choice(freelancing_wisdom)
    return f"**{wisdom['stage']}** 💼\n\n{wisdom['content']}"

def get_health_tips():
    """Developer wellness and health advice"""
    health_aspects = [
        {
            'area': 'Physical Wellness',
            'content': "Developer health requires intentional habits! 💪 I maintain proper ergonomics with adjustable desk setup, take regular breaks following the 20-20-20 rule (every 20 minutes, look at something 20 feet away for 20 seconds), and incorporate movement throughout the day. Standing desk sessions and walking meetings help combat sedentary lifestyle effects!"
        },
        {
            'area': 'Mental Health',
            'content': "Mental wellness is crucial for sustainable development careers! 🧠 Coding can be mentally intensive - I practice mindfulness, maintain work-life boundaries, and don't hesitate to step away from difficult problems. Imposter syndrome is real but temporary. Remember: every expert was once a beginner, and continuous learning is the norm!"
        },
        {
            'area': 'Eye Care',
            'content': "Protect your developer vision! 👁️ I use blue light filtering glasses, adjust monitor brightness to match ambient lighting, and ensure proper screen distance (arm's length). Regular eye exams detect issues early. Dark themes reduce eye strain during late coding sessions, and frequent breaks prevent digital eye fatigue!"
        },
        {
            'area': 'Work-Life Balance',
            'content': "Sustainable productivity requires balance! ⚖️ I set clear work hours, maintain hobby projects separate from client work, and prioritize sleep quality over coding marathons. Social connections, physical exercise, and creative outlets prevent burnout. Great code comes from rested, happy developers!"
        },
        {
            'area': 'Stress Management',
            'content': "Coding stress is manageable with right strategies! 🧘 I break complex problems into smaller tasks, maintain realistic deadlines, and celebrate small wins. Deep breathing during debugging sessions helps maintain focus. Remember: most bugs aren't emergencies, and tomorrow often brings fresh perspective to stubborn problems!"
        }
    ]
    
    aspect = random.choice(health_aspects)
    return f"**{aspect['area']}** 🏥\n\n{aspect['content']}"

def get_time():
    """Current time with context"""
    now = datetime.datetime.now()
    kenyan_time = now.strftime('%H:%M:%S')
    day_period = "morning" if now.hour < 12 else "afternoon" if now.hour < 17 else "evening"
    
    activities = {
        'morning': ['coding', 'planning new features', 'code reviews', 'standup meetings'],
        'afternoon': ['development work', 'debugging', 'client calls', 'system design'],
        'evening': ['deployment tasks', 'documentation', 'learning new tech', 'side projects']
    }
    
    current_activity = random.choice(activities[day_period])
    
    return f"⏰ Current time in Nairobi: **{kenyan_time} EAT**\n\nHaving a productive {day_period} of {current_activity}! Perfect time to discuss tech, football, or whatever interests you! 🚀"

def get_date():
    """Current date with motivational context"""
    today = datetime.date.today()
    day_name = today.strftime('%A')
    formatted_date = today.strftime('%B %d, %Y')
    
    motivational_messages = {
        'Monday': 'Fresh start to the week! Time to tackle new coding challenges! 💪',
        'Tuesday': 'Building momentum! Great day for feature development! 🔨',
        'Wednesday': 'Midweek productivity! Perfect for code reviews and optimization! ⚡',
        'Thursday': 'Almost there! Ideal for testing and deployment preparation! 🧪',
        'Friday': 'Wrapping up the week strong! Time for documentation and planning! 📝',
        'Saturday': 'Weekend vibes! Great for side projects and learning! 🎨',
        'Sunday': 'Rest and inspiration day! Planning next week\'s innovations! 🌟'
    }
    
    return f"📅 Today is **{day_name}, {formatted_date}**\n\n{motivational_messages[day_name]}"

def get_motivational():
    """Inspirational quotes and wisdom"""
    quote_categories = [
        {
            'theme': 'Coding Wisdom',
            'quotes': [
                "Code is like humor. When you have to explain it, it's bad. - Cory House",
                "Programs must be written for people to read, and only incidentally for machines to execute. - Harold Abelson",
                "Any fool can write code that a computer can understand. Good programmers write code that humans can understand. - Martin Fowler",
                "The best error message is the one that never shows up. - Thomas Fuchs",
                "First, solve the problem. Then, write the code. - John Johnson"
            ]
        },
        {
            'theme': 'Innovation & Growth',
            'quotes': [
                "Innovation distinguishes between a leader and a follower. - Steve Jobs",
                "The only way to do great work is to love what you do. - Steve Jobs",
                "Technology is best when it brings people together. - Matt Mullenweg",
                "The future belongs to those who learn more skills and combine them in creative ways. - Robert Greene",
                "Don't be afraid to give up the good to go for the great. - John D. Rockefeller"
            ]
        },
        {
            'theme': 'African Excellence',
            'quotes': [
                "If you want to go fast, go alone. If you want to go far, go together. - African Proverb",
                "Ubuntu: I am because we are. - African Philosophy",
                "The best time to plant a tree was 20 years ago. The second best time is now. - African Proverb",
                "A person is a person through other people. - African Ubuntu Philosophy",
                "When the roots of a tree begin to decay, it spreads death to the branches. - African Proverb"
            ]
        },
        {
            'theme': 'Personal Development',
            'quotes': [
                "Success is not final, failure is not fatal: it is the courage to continue that counts. - Winston Churchill",
                "The only impossible journey is the one you never begin. - Tony Robbins",
                "Excellence is not a skill, it's an attitude. - Ralph Marston",
                "Your potential is endless. Go do what you were created to do. - Paulo Coelho",
                "Growth begins at the end of your comfort zone. - Unknown"
            ]
        }
    ]
    
    category = random.choice(quote_categories)
    quote = random.choice(category['quotes'])
    
    return f"**{category['theme']}** ✨\n\n*{quote}*\n\nKeep building amazing things! 🚀"

def get_contact_info():
    """Contact information and networking"""
    contact_methods = [
        {
            'primary': 'Professional Email',
            'details': '📧 **okongomarvin971@gmail.com** - Best way to reach me for collaborations, opportunities, or technical discussions!'
        },
        {
            'primary': 'Phone Contact',
            'details': '📱 **+254 720 538 053** - Available for urgent project discussions or quick consultations!'
        },
        {
            'primary': 'LinkedIn Network',
            'details': '🔗 **LinkedIn Profile** - Let\'s connect professionally! I love networking with fellow developers, entrepreneurs, and tech enthusiasts!'
        },
        {
            'primary': 'GitHub Portfolio',
            'details': '💻 **GitHub Repository** - Check out my code, contribute to projects, or explore my open-source contributions!'
        },
        {
            'primary': 'Location',
            'details': '🇰🇪 **Based in Nairobi, Kenya** - Available for local meetups, remote collaboration, or on-site projects within the region!'
        }
    ]
    
    contact = random.choice(contact_methods)
    return f"**{contact['primary']}** 📞\n\n{contact['details']}\n\n💼 Always open to discussing new opportunities, sharing knowledge, or collaborating on exciting projects!"

def get_inspiration():
    """Inspirational thoughts and life philosophy"""
    inspirational_topics = [
        {
            'topic': 'African Tech Renaissance',
            'content': 'Africa is not just consuming technology - we\'re creating it! 🌍 From M-Pesa revolutionizing global fintech to innovative solutions addressing uniquely African challenges, our continent is leading technological innovation. As developers, we have the opportunity to build solutions that improve millions of lives!'
        },
        {
            'topic': 'The Power of Community',
            'content': 'The tech community spirit is incredible! 🤝 From Stack Overflow answers to open-source contributions, developers worldwide help each other grow. In Nairobi\'s tech scene, collaboration over competition creates amazing opportunities. Remember: lifting others lifts yourself!'
        },
        {
            'topic': 'Continuous Learning Journey',
            'content': 'Technology evolution never stops, and neither should we! 📚 Every bug teaches resilience, every feature teaches creativity, and every project teaches something new. Embrace the learning curve - today\'s challenge is tomorrow\'s expertise. Keep coding, keep growing!'
        },
        {
            'topic': 'Impact Through Code',
            'content': 'Code has the power to change lives! 💻 Every application we build, every system we optimize, and every user experience we improve has real-world impact. Whether it\'s helping businesses grow or making daily tasks easier, our work matters beyond the screen!'
        },
        {
            'topic': 'Balanced Excellence',
            'content': 'Great developers are well-rounded humans! ⚖️ Whether it\'s sports (COYS!), family time, or community involvement, life outside coding enriches our problem-solving abilities. Take breaks, pursue passions, and remember that sustainable excellence requires balance!'
        }
    ]
    
    inspiration = random.choice(inspirational_topics)
    return f"**{inspiration['topic']}** 🌟\n\n{inspiration['content']}"

# Additional specialized functions for comprehensive coverage

def get_blockchain_info():
    """Blockchain and Web3 insights"""
    blockchain_topics = [
        "Blockchain technology offers transparency and decentralization with applications far beyond cryptocurrency! 🔗 Smart contracts automate agreements, DeFi creates new financial systems, and NFTs revolutionize digital ownership.",
        "Web3 development involves understanding consensus mechanisms, gas optimization, and decentralized storage solutions! 🌐 Kenya is exploring blockchain for land records, supply chain transparency, and financial inclusion initiatives.",
        "Smart contracts are programmable agreements that execute automatically when conditions are met! ⚡ They eliminate intermediaries, reduce costs, and increase trust in digital transactions."
    ]
    return random.choice(blockchain_topics)

def get_gaming_info():
    """Game development and entertainment tech"""
    gaming_insights = [
        "Game development combines programming, art, and storytelling! 🎮 Unity and Unreal Engine provide powerful platforms for creating immersive experiences across multiple platforms.",
        "Mobile gaming is huge in Kenya! 📱 Casual games work excellently on affordable Android devices, and the market for locally-relevant gaming content is growing rapidly.",
        "Entertainment technology requires smooth performance, engaging UX, and often real-time features! 🎬 From streaming platforms to interactive media, the technical challenges are fascinating."
    ]
    return random.choice(gaming_insights)

def get_photography_info():
    """Photography and visual technology"""
    photo_insights = [
        "Kenya's diverse landscapes offer incredible photography opportunities! 📸 From wildlife in Maasai Mara to urban architecture in Nairobi, there's endless visual inspiration.",
        "Mobile photography has democratized visual storytelling! 📱 Modern smartphone cameras combined with AI-powered editing apps create professional-quality results.",
        "Image processing technology enables real-time filters, automated editing, and AI-enhanced photography workflows! 🖼️ Computer vision applications are transforming how we capture and process visual content."
    ]
    return random.choice(photo_insights)

def get_music_info():
    """Music technology and Kenyan music scene"""
    music_insights = [
        "Kenyan music spans from traditional benga to modern Afrobeat, hip-hop, and gospel! 🎵 Technology is democratizing music production and distribution globally.",
        "Digital music platforms like Spotify, Boomplay, and YouTube enable Kenyan artists to reach international audiences! 🌍 Local studios in Nairobi produce world-class content.",
        "Music technology involves audio processing, streaming infrastructure, and recommendation algorithms! 🎧 The intersection of music and code creates fascinating technical challenges."
    ]
    return random.choice(music_insights)

def get_food_tech_info():
    """Food technology and Kenyan cuisine"""
    food_insights = [
        "Kenyan cuisine features ugali, nyama choma, sukuma wiki, and pilau - hearty, flavorful comfort foods! 🍽️ Food delivery technology is growing rapidly in urban areas.",
        "Food tech includes delivery optimization, inventory management, and quality tracking systems! 📦 Apps like Jumia Food and Uber Eats are changing how Kenyans access restaurants.",
        "Farm-to-table technology uses IoT sensors, supply chain tracking, and quality assurance systems! 🌾 Kenya's agricultural sector benefits from modern technological solutions."
    ]
    return random.choice(food_insights)

def get_travel_info():
    """Travel technology and Kenya tourism"""
    travel_insights = [
        "Kenya offers incredible diversity - from Maasai Mara wildlife to Diani Beach coastline! 🦁 Tourism technology enables mobile bookings, virtual tours, and digital payments.",
        "Nairobi is a vibrant modern city with growing tech scene and proximity to national parks! 🏙️ Digital transformation in tourism creates better visitor experiences.",
        "Travel technology includes booking systems, route optimization, and location-based services! ✈️ Kenya's tourism industry increasingly relies on digital solutions."
    ]
    return random.choice(travel_insights)

# Utility functions for enhanced responses

def get_random_emoji_set():
    """Get random emoji set for enhanced responses"""
    emoji_sets = [
        ['🚀', '⚡', '💻', '🎯'],
        ['🌟', '💡', '🔥', '✨'],
        ['🎉', '🎊', '🌈', '🦄'],
        ['🔬', '🧠', '⚙️', '🛠️'],
        ['🏆', '💪', '🌍', '🚀']
    ]
    return random.choice(emoji_sets)

def get_contextual_greeting():
    """Get time-appropriate greeting"""
    hour = datetime.datetime.now().hour
    
    if 5 <= hour < 12:
        return random.choice(["Good morning!", "Habari za asubuhi!", "Morning vibes!", "Fresh start! ☀️"])
    elif 12 <= hour < 17:
        return random.choice(["Good afternoon!", "Habari za mchana!", "Productive afternoon!", "Midday energy! 🌤️"])
    elif 17 <= hour < 22:
        return random.choice(["Good evening!", "Habari za jioni!", "Evening greatness!", "Sunset coding! 🌆"])
    else:
        return random.choice(["Good evening!", "Working late!", "Night owl session!", "Burning midnight oil! 🌙"])

def get_seasonal_context():
    """Get seasonal context for responses"""
    month = datetime.datetime.now().month
    
    if month in [12, 1, 2]:  # Dry season
        return "Perfect weather for outdoor coding sessions! ☀️"
    elif month in [3, 4, 5]:  # Long rains
        return "Rainy season - great for indoor development marathons! 🌧️"
    elif month in [6, 7, 8]:  # Cool dry season
        return "Cool weather perfect for focused coding! 🌤️"
    else:  # Short rains
        return "Short rains season - cozy coding weather! 🌦️"

# Export all functions for easy importing
__all__ = [
    'get_personal_info', 'get_technical_skills', 'get_projects', 'get_experience',
    'get_football_info', 'get_rugby_info', 'swahili_translations', 'get_kenyan_tech',
    'get_ai_ml_info', 'get_mobile_dev_tips', 'get_devops_insights', 'get_career_advice',
    'get_security_tips', 'get_university_advice', 'get_freelancing_tips', 'get_health_tips',
    'get_time', 'get_date', 'get_motivational', 'get_contact_info', 'get_inspiration',
    'get_blockchain_info', 'get_gaming_info', 'get_photography_info', 'get_music_info',
    'get_food_tech_info', 'get_travel_info', 'get_random_emoji_set', 'get_contextual_greeting',
    'get_seasonal_context'
]

if __name__ == "__main__":
    # Test all functions
    print("Testing Marvin's Response Functions:")
    print("=" * 50)
    
    test_functions = [
        ('Personal Info', get_personal_info),
        ('Technical Skills', get_technical_skills),
        ('Projects', get_projects),
        ('Football Passion', get_football_info),
        ('Swahili Lesson', swahili_translations),
        ('Time', get_time),
        ('Motivation', get_motivational)
    ]
    
    for name, func in test_functions:
        print(f"\n🔍 {name}:")
        print("-" * 30)
        try:
            result = func()
            print(result[:200] + "..." if len(result) > 200 else result)
        except Exception as e:
            print(f"Error: {e}")
    
    print("\n✅ All functions loaded successfully!")