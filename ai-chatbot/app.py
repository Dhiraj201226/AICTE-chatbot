import streamlit as st
from chatbot import ChatBot

# Page Configuration
st.set_page_config(
    page_title="Campus Assistant Bot",
    page_icon="🎓",
    layout="wide"
)

# Load rule-based chatbot
@st.cache_resource
def load_chatbot():
    return ChatBot()

chatbot = load_chatbot()

# Initialize session state for messages and conversation history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Welcome to the University! I am your Campus Assistant Bot. How can I help you today? (Try asking about library, fees, hostels, or campus map)"}
    ]

# Sidebar layout
with st.sidebar:
    st.title("🎓 Campus Assistant")
    st.markdown("Your virtual guide for all university queries.")
    
    # New Chat / Clear Chat functionality
    if st.button("New Chat", key="new_chat_btn", use_container_width=True):
        st.session_state.messages = [
            {"role": "assistant", "content": "Welcome to the University! I am your Campus Assistant Bot. How can I help you today? (Try asking about library, fees, hostels, or campus map)"}
        ]
        st.rerun()
        
    st.markdown("---")
    st.markdown("### Chat History")
    st.markdown(f"**Messages:** {len(st.session_state.messages)}")
    
    st.markdown("---")
    st.markdown("### About")
    st.info(
        "This is a Rule-Based Campus Assistant Chatbot built with Streamlit. "
        "It helps students find information about the library, fees, and hostels, "
        "fulfilling the AICTE assignment requirements."
    )

# Main Chat Interface
st.title("Campus Assistant Bot")
st.markdown("Ask me anything about the university!")

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
prompt = st.chat_input("Ask about the library, fees, or hostels...")
if prompt:
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Generate bot response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        with st.spinner("Typing..."):
            response, _ = chatbot.generate_response(prompt)
            message_placeholder.markdown(response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})
