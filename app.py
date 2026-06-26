import streamlit as st
from google import genai
from google.genai import types

# 1. Page Config (Wide mode for side-by-side columns)
st.set_page_config(layout="wide", page_title="AI Code Debugger", page_icon="🤖")

st.title("🤖 Smart AI Code Debugger")
st.caption("Paste your buggy code on the left, and let AI automatically fix it on the right.")
st.markdown("---")

# 2. Sidebar Settings
st.sidebar.header("⚙️ Configuration")
language = st.sidebar.selectbox(
    "Select Programming Language", 
    ["Python", "JavaScript", "Java", "C++", "C#", "HTML/CSS", "SQL"]
)

# Sidebar instructions to add the API key safely
api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")

# 3. Side-by-Side Layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("❌ Buggy Code")
    user_code = st.text_area(
        "Paste your code here:", 
        height=400, 
        placeholder=f"// Paste your broken {language} code here..."
    )
    debug_button = st.button("Fix Code 🚀", use_container_width=True)

with col2:
    st.subheader("✅ Debugged Code")
    
    if debug_button:
        if not api_key:
            st.error("⚠️ Please enter your Gemini API Key in the sidebar to proceed.")
        elif not user_code.strip():
            st.warning("⚠️ Please paste some code to debug first.")
        else:
            with st.spinner("AI is analyzing and fixing your code..."):
                try:
                    # Initialize the Gemini Client with the provided key
                    client = genai.Client(api_key=api_key)
                    
                    # Construct a clear prompt for the AI
                    system_instruction = (
                        f"You are an expert AI software engineer. The user will provide {language} code that contains bugs. "
                        "Your job is to fix all bugs, optimize the code, and return exactly two things:\n"
                        "1. The corrected code block wrapped inside clean markdown triple backticks.\n"
                        "2. A brief, bulleted explanation of what bugs were found and how you fixed them."
                    )
                    
                    # Call the Gemini model
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=user_code,
                        config=types.GenerateContentConfig(
                            system_instruction=system_instruction,
                            temperature=0.2,
                        )
                    )
                    
                    # Display the AI's response in the right column
                    st.success("Bugs resolved successfully!")
                    st.markdown(response.text)
                    
                except Exception as e:
                    st.error(f"An error occurred: {e}")
    else:
        st.info("Your clean code and bug explanations will appear here once you hit 'Fix Code'.")
