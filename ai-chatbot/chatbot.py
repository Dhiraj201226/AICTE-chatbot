import re
import time

class ChatBot:
    def __init__(self):
        self.bot_name = "CampusBot"
        
        self.rules = {
            r'\b(hi|hello|hey|greetings)\b': 
                "Hello! I am your University Campus Assistant. How can I help you today?",
            r'\b(library|books|study)\b': 
                "The University Library is open Monday to Friday from 8:00 AM to 10:00 PM, and weekends from 10:00 AM to 6:00 PM.",
            r'\b(fee|fees|payment|tuition)\b': 
                "Tuition fees for the upcoming semester are due by August 30th. You can pay via the student portal online.",
            r'\b(hostel|dorm|accommodation)\b': 
                "Hostel registration is currently open. Please contact the Accommodation Office at hostel@university.edu for room availability.",
            r'\b(map|location|where is|navigate)\b': 
                "You can find an interactive campus map on the university app. The main administrative building is located in the North Wing.",
            r'\b(contact|admin|helpdesk|support)\b': 
                "The university helpdesk can be reached at 555-0199 or support@university.edu.",
            r'\b(thank|thanks|bye|goodbye)\b': 
                "You're very welcome! Have a great day on campus!"
        }
        
        self.fallback = "I'm sorry, I didn't quite catch that. I am a Campus Assistant bot. Try asking me about the library, fees, hostels, or campus locations!"

    def generate_response(self, user_input, history_ids=None):
        time.sleep(0.5)
        
        user_input_lower = user_input.lower()
        
        for pattern, response in self.rules.items():
            if re.search(pattern, user_input_lower):
                return response, None
                
        return self.fallback, None
