This is an interactive, web-based Context-Aware Code Tutor written in Python using FastAPI. The program 
allows users to submit source code through a browser interface and receive structured analysis, design 
feedback, and learning-oriented explanations. The system combines static program analysis with an LLM-style 
semantic reasoning layer to simulate how an intelligent programming tutor would evaluate and explain 
user-written code. The tutor is intentionally lightweight and self-contained, focusing on architectural 
clarity and reasoning quality rather than heavy machine learning dependencies or external services.

Included Files:

    - app.py is the main backend application responsible for request handling, analysis orchestration, and    
      API routing.

    - analysis_utils.py contains static code analysis logic using Python’s AST to extract structure, metrics, 
      and potential code smells.

    - llm_clients.py implements a Claude-style semantic reasoning layer that generates explanations,   
      critiques, and learning prompts.

    - static/index.html provides the frontend interface for submitting code and viewing feedback.

User Requirements:

    - Python 3.9 or newer

    - Terminal or command-line environment

    - Modern web browser (Chrome, Firefox, Safari, etc.)

Features:

    - Accepts user-submitted Python code through a web interface.

    - Performs AST-based static analysis to extract functions, loops, conditionals, and return behavior.

    - Computes basic complexity metrics and detects common code smells.

    - Generates structured, tutor-style feedback including summaries, issues, improvement suggestions, and 
      quiz questions.

    - Clean separation between analysis, reasoning, and presentation layers.

    - Fully self-contained; no external APIs or large machine learning frameworks required.

Structure of the Program:

    - Section 0: Initialize the FastAPI application and configure static file serving.

    - Section 1: Define request schemas and API routes for code submission and analysis.

    - Section 2: Perform static analysis using Python’s AST to gather structural metrics and detect potential 
      issues.

    - Section 3: Generate semantic explanations and educational feedback using a Claude-inspired reasoning 
      layer.

    - Section 4: Return structured JSON responses and render results dynamically in the frontend interface.

Design Notes:

    - Static analysis is deterministic and lightweight, enabling fast feedback without model inference.

    - The tutoring layer is designed to mirror LLM-style reasoning while remaining modular and replaceable.

    - Backend logic and frontend rendering are cleanly separated to allow future expansion.

    - The system prioritizes clarity, pedagogy, and extensibility over exhaustive correctness checking.

    - No external code analysis services or cloud APIs are required in the current version.

Efficiency:

    - Static Analysis (AST Traversal):
        Time Complexity: O(n), where n is the number of AST nodes
        Space Complexity: O(n)

    - Tutor Feedback Generation:
        Time Complexity: O(n), proportional to code length
        Space Complexity: O(1)

    - Overall Application:
        Time Complexity: O(n) per submission
        Space Complexity: O(n)

How to Run:

    - Install Dependencies with the following command: pip install fastapi uvicorn pydantic

    - Run the server with the following command: python app.py

    - Open a browser and enter the following: http://127.0.0.1:8000

    - Paste the python code you want to analyze into the indicated box, and click the Analyze & Explain
      button for quality feedback