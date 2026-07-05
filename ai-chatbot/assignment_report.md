# 1. Project Title
University Campus Assistant Chatbot: An Interactive Rule-Based Information Retrieval System

# 2. Project Objective & Description

**Primary Objective:** 
The primary objective of this project is to design, develop, and deploy a highly functional and responsive chatbot that acts as a virtual "Campus Assistant." It is specifically engineered to address the common pain points of university students—such as finding library hours, navigating the campus, keeping track of tuition fee deadlines, and applying for hostel accommodations—by providing immediate, automated, and accurate responses.

**Detailed Description:** 
Chatbots have become an essential tool in modern institutions for handling repetitive inquiries, reducing administrative overhead, and improving user experience. This project explores the fundamental concepts of how chatbots work by implementing a structured conversation flow. 

Unlike generative AI models that can hallucinate or provide off-topic answers, this chatbot is built using a deterministic, rule-based logic mechanism. This approach was chosen to guarantee 100% accuracy in the information provided, which is critical for a university setting where incorrect deadlines or policies can negatively impact students. 

The chatbot features a conversational interface where users can type their queries in natural language. The backend processes this input, identifies the core intent, and maps it to a predefined logical response. To ensure a robust user experience, the system includes a fallback mechanism: if the user asks a question outside the chatbot's domain (e.g., about a specific syllabus), the bot gracefully admits its limitation and redirects the user to its supported topics.

# 3. Technologies Used

This project was built from scratch using a modern, lightweight technology stack:

- **Python (3.8+)**: 
  Python was selected as the core programming language due to its extensive ecosystem for string manipulation and rapid application development. It handles the backend logic, session state management, and intent routing.
  
- **Streamlit Framework**: 
  Streamlit is a powerful open-source Python library used to create custom web applications for machine learning and data science projects. In this project, it was utilized to build the frontend User Interface (UI). Streamlit allowed for the rapid development of a modern, responsive chat interface (using `st.chat_message` and `st.chat_input`) without the need to write complex HTML, CSS, or JavaScript. It also natively handles session states, which is crucial for maintaining the chat history as the user interacts with the bot.

- **Regular Expressions (Regex) `re` Module**: 
  The intelligence of the chatbot is powered by Python's built-in `re` module. Instead of relying on a heavy Natural Language Processing (NLP) model, the bot uses regex pattern matching to perform intent recognition. By analyzing the user's input for specific keywords and word boundaries (e.g., `\b(fee|fees|payment)\b`), the system can accurately determine what the user is asking and trigger the corresponding response.

- **Time Module**:
  Used to implement artificial typing delays (`time.sleep()`), which simulates a more natural, human-like conversational cadence rather than returning text instantly.

# 4. Screenshots with Explanation

*(Student Note: Paste the screenshot you just took right below this line)*

**Detailed Screenshot Description & Flow Analysis:**

The provided screenshot captures the entire end-to-end conversation flow and demonstrates the fulfillment of the project requirements:

1. **User Interface & UX Design**: 
   - On the left, the sidebar clearly displays the title "Campus Assistant," a "New Chat" button to reset the conversation state, and an "About" section that provides context about the bot's rule-based nature.
   - The main chat window features distinct visual bubbles for the user and the assistant, making the conversation easy to read.

2. **Welcome Message & Onboarding**: 
   - The conversation begins with a proactive welcome message from the bot: *"Welcome to the University! I am your Campus Assistant Bot..."* This establishes the bot's persona and immediately guides the user by suggesting valid topics (library, fees, hostels, map), which is a best practice in chatbot design.

3. **Intent Recognition (Meaningful Interactions)**: 
   - **Interaction 1 (Library Intent):** The user asks, *"Tell me abotut the Library and its timing"*. Despite a typo ("abotut"), the bot successfully identifies the "library" keyword and outputs the precise opening hours.
   - **Interaction 2 (Fees Intent):** The user asks, *"Do you have any information about fees?"*. The bot extracts the "fees" intent and immediately provides the crucial August 30th deadline and payment portal information.
   - **Interaction 3 (Hostel Intent):** The user asks, *"What about hostel allotment?"*. The bot matches the "hostel" keyword and provides the contact email for the accommodation office.

4. **Robust Error Handling (Fallback Mechanism)**:
   - The user asks an out-of-domain question: *"Can you plz share the syllabus for VJTI TY CS batch?"*. Because the keywords in this query do not match any of the predefined rules, the chatbot triggers its fallback mechanism. It replies with a polite error response: *"I'm sorry, I didn't quite catch that. I am a Campus Assistant bot. Try asking me about..."* This prevents the bot from breaking or generating a nonsensical answer, successfully guiding the user back to the supported conversational tracks.

# 5. Project Links

- **Source Code / GitHub Repository:** [Insert your GitHub repository link here]
- **Project Execution:** The project can be run locally using the command `streamlit run app.py`. The core logic is contained within `chatbot.py` and the UI is defined in `app.py`.

# 6. Conclusion & Summary

**Project Outcomes Summary:** 
The development of the Campus Assistant Chatbot was highly successful. The project resulted in a fully functional, web-based application that can interact with users in real-time, maintain conversation history, and provide highly accurate, domain-specific information. By relying on rule-based logic rather than a generative AI model, the chatbot guarantees factual correctness, requires minimal computational resources, and responds almost instantaneously.

**Key Learnings:** 
Throughout the lifecycle of this assignment, several core concepts of chatbot development and software engineering were mastered:
- **Conversation Flow Design:** Learned how to structure a user's interaction from the initial onboarding/welcome message to the resolution of their query.
- **Intent Parsing:** Gained practical experience in using Regular Expressions (Regex) as a lightweight alternative to NLP for identifying user intents based on keyword extraction.
- **State Management:** Understood the importance of session states in web applications to preserve chat history across page reruns.
- **Error Handling:** Realized the critical importance of designing graceful fallback responses to manage user expectations when they ask out-of-scope questions.
- **UI/UX Implementation:** Successfully utilized the Streamlit framework to rapidly prototype and deploy a modern, responsive chat interface.
