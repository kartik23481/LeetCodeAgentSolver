# LeetCodeAgentSolver: Multi-Agent DSA Solver with Auto-Correction & Submission 🤖✨

This project implements an autonomous multi-agent system designed to solve Data Structures and Algorithms (DSA) problems, verify the solutions, and automatically submit them to LeetCode. It leverages AI reasoning (Gemini 2.5 Flash via Autogen), secure code execution (Docker), and browser automation (Playwright) to create a complete end-to-end pipeline.

[![Watch the Demo Video](https://img.youtube.com/vi/NHhlyUG9AS4/maxresdefault.jpg)](https://www.youtube.com/watch?v=NHhlyUG9AS4)
<br>*Click the thumbnail to watch a video demonstration of the project.*

---

## ✨ Key Features

* **Multi-Agent Architecture:** Utilizes Autogen to orchestrate two specialized agents:
    * **Problem Solver Agent (Gemini 2.5 Flash):** Interprets DSA problems, generates potential Python solutions, and validates logic based on execution results.
    * **Code Executor Agent (Docker):** Securely executes the generated code within an isolated Docker container to test against example cases and runs scripts provided by the Solver Agent (e.g., for saving the final code).
* **Self-Correcting Feedback Loop:** Enables the Problem Solver Agent to iteratively debug and refine solutions based on feedback (errors or wrong output) from the Code Executor until the code is verified.
* **Automated LeetCode Submission:** Uses Playwright for browser automation, handling session-based login, problem navigation, code entry (using the saved, verified solution), and submission.
* **End-to-End Autonomous Pipeline:** Delivers a fully automated workflow: `User Input (Problem Slug)` -> `Solution Generation` -> `Iterative Verification & Refinement` -> `Code Saving` -> `Automated Submission`.

---

## 📊 Workflow Diagram

The diagram below illustrates the control flow between the user, the agents, and the LeetCode submission script:

![AutoDSASolver Control Flow](workflow_diagram1.png)


---

## 🛠️ Technology Stack

* **AI Agents & Orchestration:** Microsoft Autogen
* **Large Language Model (LLM):** Google Gemini 2.5 Flash
* **Programming Language:** Python
* **Secure Execution:** Docker
* **Browser Automation:** Playwright
* **User Interface (Optional):** Streamlit

---

## 📂 Project Structure

* **`CodeGaurdian/`**: Core logic for the agent system.
    * **`agents/`**: Defines the individual AI agents.
        * `code_executor_agent.py`: Agent responsible for running code in Docker.
        * `problem_solver_agent.py`: Agent responsible for interpreting problems and generating/refining code (powered by Gemini).
    * **`config/`**: Configuration files and Docker utilities.
        * `constants.py`: Project-level constants.
        * `docker_container.py`: Logic related to managing the Docker container.
        * `docker_utils.py`: Utility functions for Docker interactions.
        * `settings.py`: Application settings (e.g., API keys - ensure this is handled securely).
* **`team/`**: Defines how the agents collaborate.
    * `DSA_Solving_Team.py`: Orchestrates the interaction between the Problem Solver and Code Executor agents (likely using Autogen).
* **`temp/`**: Temporary file storage .
* `app.py`: Main script to run the application (potentially the Streamlit UI or the main pipeline script).
* `autogen_venv_requirements.txt`: Python package dependencies.
* `leetcode_submission.py`: Script using Playwright to automate code submission to LeetCode.
* `leetcode_state.json`: File probably used by Playwright to store session state/cookies for login persistence.
* `.env`: Environment variables (e.g., API keys).
* `README.md`: This file.

---

## 🚀 Setup and Run

**1. Clone the Repository:**

```bash
git clone [https://github.com/kartik23481/LeetCodeAgentSolver.git](https://github.com/kartik23481/LeetCodeAgentSolver.git)
cd LeetCodeAgentSolver