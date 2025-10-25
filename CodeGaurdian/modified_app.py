# .\autogen_venv1\Scripts\Activate.ps1

import re
import html
import os
import asyncio
import streamlit as st
from team.DSA_Solving_Team import get_dsa_solver_team_and_docker
from config.docker_utils import start_docker_container, stop_docker_container
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.base import TaskResult
from leetcode_submission import submit_to_leetcode


st.markdown("""
    <style>
        header {visibility: hidden;}
        .stApp {margin-top: -50px;}
    </style>
""", unsafe_allow_html=True)

# ------------------ PAGE HEADER ---------------------
st.markdown("""
<h1 style='font-size: 40px; margin-bottom: 5px;'>🛡️ CodeGuardian - DSA Problem Solver</h1>
<h3 style='color: #4B0082; font-weight: 500; margin-top: 0px;'>Your Personal DSA AI Assistant 🤖</h3>
<p style='font-size: 16px; color: #333333;'>
💡 <i>Ask any DSA problem and get explanations with code solutions like ChatGPT, tailored for your learning.</i>
</p>
""", unsafe_allow_html=True)

# ------------------ CUSTOM DARK THEME ---------------------
st.markdown("""
<style>
/* Whole app background with gradient */
.stApp {
    background: linear-gradient(135deg, #0f0f0f, #1a1a1a, #000000);
    color: #EAEAEA;
    font-family: 'Segoe UI', sans-serif;
}
         
/* Main header */
h1 {
    color: #FFD700 !important;  /* Vibrant Gold */
    font-weight: bold;
    text-align: center;
    text-shadow: 0px 0px 10px #FFD700, 0px 0px 20px #FF8C00;
}

/* Sub-header */
h3 {
    color: #00FFFF !important; /* Vibrant Cyan */
    font-weight: 600;
    text-align: center;
    text-shadow: 0px 0px 10px #00FFFF, 0px 0px 20px #1E90FF;
}

/* Paragraph text */
p {
    color: #EAEAEA !important;
    font-size: 16px;
    text-align: center;
}

/* User input box */
textarea {
    background-color: #111111 !important; 
    color: #00FF7F !important; /* Spring Green text */
    border: 1px solid #FFD700 !important;
    border-radius: 10px;
    padding: 10px;
    box-shadow: 0px 0px 10px #FFD700;
}



/* Code block styling */
code, pre {
    background-color: #1e1e1e !important; /* VS Code dark bg */
    color: #dcdcdc !important;  /* Light gray text */
    border-radius: 10px;
    padding: 12px;
    font-size: 15px;
    font-family: 'Fira Code', monospace;
    line-height: 1.5;
    box-shadow: 0px 0px 12px rgba(0, 255, 127, 0.5);
    overflow-x: auto;
    white-space: pre-wrap;
}
            
/* Remove those weird background highlights */
.highlight, .stCodeBlock, pre code, code span {
    background: transparent !important;
    box-shadow: none !important;
}
            
/* Syntax highlighting */
code .hljs-keyword { color: #569CD6 !important; font-weight: bold; }   /* keywords */
code .hljs-string { color: #CE9178 !important; }  /* strings */
code .hljs-number { color: #B5CEA8 !important; }  /* numbers */
code .hljs-comment { color: #6A9955 !important; font-style: italic; } /* comments */
code .hljs-function { color: #DCDCAA !important; } /* functions */
code .hljs-class { color: #4EC9B0 !important; }   /* classes */

/* Default button style */
/* Make Streamlit primary buttons visible with dark background + white text */
div.stButton > button:first-child {
    background-color: #222 !important;  /* Dark grey default */
    color: white !important;            /* White text */
    border-radius: 12px !important;
    padding: 10px 20px !important;
    font-size: 16px !important;
    font-weight: bold !important;
    border: none !important;
    transition: all 0.3s ease-in-out;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}

/* Fix the <p> inside button */
div.stButton > button:first-child p {
    color: white !important;
    margin-left: 6px !important;
}

/* Hover effect → Red */
div.stButton > button:first-child:hover {
    background: linear-gradient(135deg, #ff4b2b, #ff416c) !important;
    color: white !important;
    transform: scale(1.05);
    box-shadow: 0px 0px 15px rgba(255, 75, 43, 0.6);
}

/* Keep text white on hover */
div.stButton > button:first-child:hover p {
    color: white !important;
}
            
h4, h3, h2, h1 {
    color: #4ade80 !important;   /* Aesthetic soft green (tailwind green-400) */
    font-weight: bold !important;
    text-shadow: 0px 0px 6px rgba(74, 222, 128, 0.6); /* Subtle glow */
}

/* Ctrl+Enter hint (secondary label) */
div.stButton > button:first-child span {
    color: #fff !important;        /* Make hint white */
    opacity: 0.9 !important;       /* Slightly brighter */
    font-size: 12px !important;
}




/* Spinner text */
.spinner p {
    color: #FF69B4 !important; /* Hot Pink */
    font-weight: 600;
    text-shadow: 0px 0px 10px #FF1493;
}
            
/* Force all response text to white */
.stMarkdown, .stMarkdown p, .stMarkdown div, p {
    color: #FFFFFF !important;
}

div.agent-heading, .stMarkdown div.agent-heading, .stMarkdown p.agent-heading {
    color: #4ade80 !important;  /* Soft green */
    font-weight: bold !important;
    font-size: 20px !important;
    text-shadow: 0px 0px 6px rgba(74, 222, 128, 0.6);
}
            
/* 🔹 Make cursor visible in text areas */
textarea, .stTextArea textarea, .stTextInput input {
    caret-color: #00FF7F !important;  /* Bright green cursor */
}

/* 🔹 Fix placeholder text color (like Ctrl+Enter) */
textarea::placeholder, 
.stTextArea textarea::placeholder, 
.stTextInput input::placeholder {
    color: #AAAAAA !important;   /* Light gray */
    opacity: 1 !important;
}

</style>
""", unsafe_allow_html=True)

# ------------------ INPUT ---------------------------
TASK = st.text_area("🔎 **Enter your DSA problem here:**", height=300)


# ------------------ SESSION STATE -------------------
if "task_run" not in st.session_state:
    st.session_state.task_run = False

if "task_completed" not in st.session_state:
    st.session_state.task_completed = False

# ------------------ ASYNC RUN FUNCTION -------------
async def run(team, docker, TASK):
    await start_docker_container(docker)

    async for message in team.run_stream(task=TASK):
        if(isinstance(message,TaskResult)):
            print("Stop Reason :",message.stop_reason)
        else:
            print(message.source+":")
            print(message.content)
            print("==" * 20)       
        yield message


# ------------------ RUN BUTTON ---------------------
if st.button("🚀 Run"):
    st.session_state.task_run = True
    st.session_state.task_completed = False  # reset on new run


# ------------------ AGENT EXECUTION ----------------
if st.session_state.task_run and not st.session_state.task_completed:

    async def collect_messages():
        dsa_solver_team, docker = await get_dsa_solver_team_and_docker()

        spinner_css = """
        <style>
        .spinner { border: 4px solid #f3f3f3; border-top: 4px solid #4B0082; border-radius: 50%; width: 30px; height: 30px; animation: spin 1s linear infinite; margin: auto; }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
        </style>
        """
        st.markdown(spinner_css, unsafe_allow_html=True)

        spinner_placeholder = st.empty()
        spinner_placeholder.markdown("<div class='spinner'></div><p style='text-align:center;'>Generating First response... Please wait.</p>", unsafe_allow_html=True)

        async for msg in run(dsa_solver_team, docker, TASK):
            spinner_placeholder.empty()

            with st.container():
                st.markdown("<br>", unsafe_allow_html=True)

                # ----- TaskResult -----
                if isinstance(msg, TaskResult):
                    st.markdown(f"<div style='color:gray;font-weight:bold;'>🔚 Stop Reason: {msg.stop_reason}</div>", unsafe_allow_html=True)
                    await stop_docker_container(docker)
                    st.session_state.task_completed = True
                    break

                # ----- TextMessage -----
                elif isinstance(msg, TextMessage):
                    cleaned_content = msg.content.replace("[START]", "").replace("[END]", "").strip()
                    segments = re.split(r"(```python.*?```)", cleaned_content, flags=re.DOTALL)

                    st.markdown(f"<div style='font-weight:bold; color:green; font-size:16px;'>🗨️ {msg.source} Response:</div>", unsafe_allow_html=True)
                    for segment in segments:
                        if segment.startswith("```python"):
                            code_content = segment.replace("```python", "").replace("```", "").strip()
                            st.code(code_content, language='python')
                        else:
                            formatted_content = html.escape(segment).replace("\n", "<br>")
                            st.markdown(f"<div style='margin-top:5px; color:#222222; font-weight:600; font-size:15px;'>{formatted_content}</div>", unsafe_allow_html=True)

                # ----- Unknown message type -----
                else:
                    st.markdown(f"<div style='color:red;font-weight:bold;'>⚠️ Unknown message type: {msg}</div>", unsafe_allow_html=True)

            # Spinner placeholder INSIDE container for bottom placement
            spinner_placeholder = st.empty()
            spinner_placeholder.markdown("<div class='spinner'></div><p style='text-align:center;'>Waiting for next response... Please wait.</p>", unsafe_allow_html=True)

        # Finally clear spinner at end
        spinner_placeholder.empty()

    asyncio.run(collect_messages())
 
# ------------------ READ SOLUTION FROM FILE --------
try:
    with open("temp/solution.py", "r") as file:
        solution_code = file.read()
except FileNotFoundError:
    solution_code = ""
    st.error("❌ `temp/solution.py` file not found. Please ensure it exists in the current directory.")

# ------------------ SUBMISSION CONFIRMATION --------
if st.session_state.task_completed:
    st.markdown("""
        <hr style="margin-top:30px; margin-bottom:20px;">
        <div style='text-align: center;'>
            <span style='font-size: 18px; color: #444; font-weight: 500;'>
                ✅ Do you want to submit this solution to LeetCode?
            </span>
        </div>
    """, unsafe_allow_html=True)

    submit_confirm = st.radio(
        "Please confirm submission:",
        ["No", "Yes"],
        horizontal=True,
        index=0,
        key="submit_confirm"
    )

    if submit_confirm == "Yes":
        # Ask for problem slug only if submission is chosen
        raw_input = st.text_input("🔗 **Enter the LeetCode problem slug (e.g., Two Sum):**")
        problem_slug = re.sub(r'[^a-z0-9]+', '-', raw_input.strip().lower()).strip('-')

        if st.button("🚀 Submit to LeetCode"):
            if problem_slug.strip() != "" and solution_code.strip() != "":
                with st.spinner("🔄 **Submitting your solution to LeetCode... Please wait.**"):
                    os.system(f"python leetcode_submission.py --slug {problem_slug} --solution_file temp/solution.py")
                st.success("🎉 **Submission triggered successfully! Check your LeetCode for results.**")
            else:
                st.error("❌ Please enter the problem slug and ensure solution code is loaded.")
    else:
        st.info("ℹ️ **Submission not triggered.** Select 'Yes' to enable submission.")
