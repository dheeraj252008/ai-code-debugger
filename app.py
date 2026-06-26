import streamlit as st
from google import genai
from google.genai import types

# 1. Page Configuration (Centered, clean layout for students)
st.set_page_config(layout="centered", page_title="Student AI Debugger", page_icon="🎓")

st.title("🎓 Student AI Code Debugger")
st.write("Paste your broken code below, and the AI will fix it and explain the errors instantly!")
st.markdown("---")

# 2. Simple Language Dropdown
language = st.selectbox(
    "Select Programming Language:", 
    ["Python", "JavaScript", "Java", "C++", "C#", "HTML/CSS", "SQL"]
)

# 3. Code Input Area
user_code = st.text_area(
    "❌ Paste your buggy code here:", 
    height=250, 
    placeholder=f"# Paste your broken {language} code here..."
)

debug_button = st.button("Fix My Code ✨", use_container_width=True)

st.markdown("---")

# 4. Action and Output Layout (All flowing downwards)
if debug_button:
    if not user_code.strip():
        st.warning("⚠️ Please paste some code first!")
    else:
        # Securely pull the hidden API key from Streamlit's backend settings
        if "GEMINI_API_KEY" not in st.secrets:
            st.error("⚠️ System Error: API Key is missing from application secrets.")
        else:
            with st.spinner("Analyzing your code and fixing bugs..."):
                try:
                    # Initialize client with hidden key
                    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
                    
                    system_instruction = (
                        f"You are a friendly, helpful computer science teacher. The student will give you {language} code with bugs. "
                        "First, provide ONLY the clean, fully corrected code block inside markdown triple backticks. "
                        "Second, provide a section titled '📝 What went wrong & how to fix it:' written in simple, encouraging, student-friendly language."
                    )
                    
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=user_code,
                        config=types.GenerateContentConfig(
                            system_instruction=system_instruction,
                            temperature=0.2,
                        )
                    )
                    
                    # Split the response to display the fixed code first, then the explanation below it
                    st.success("🎉 Code Fixed! Check the results below:")
                    st.markdown(response.text)
                    
                except Exception as e:
                    st.error(f"An error occurred: {e}")
else:
    st.info("💡 Click 'Fix My Code' to see the corrected version and explanations pop up right here.")
