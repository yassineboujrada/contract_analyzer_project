# AI Contract Reviewer

## Overview

The **AI Contract Reviewer** is a powerful and intelligent application designed to automate and enhance the analysis of legal contracts. Leveraging Google's advanced Gemini models, this tool dissects PDF contracts to provide comprehensive insights into their structure, identify potential legal risks, and highlight strategic negotiation points. The results are presented through an intuitive and visually appealing web interface built with Streamlit.

---

## Features

* **PDF Text Extraction**: Seamlessly extracts text from uploaded PDF contract documents.

* **Modular AI Agents**: Utilizes specialized AI agents for distinct analysis tasks:

    * **Contract Structure Analysis**: Identifies parties, dates, objectives, and main clauses.

    * **Legal Compliance Analysis**: Pinpoints legal risks, problematic clauses, missing clauses, and non-conformities with general laws.

    * **Negotiation Strategy Analysis**: Uncovers weaknesses, opportunities for improvement, unbalanced clauses, and prioritizes negotiation points.

* **Centralized Management**: A Manager Agent orchestrates the entire analysis workflow and synthesizes findings into a cohesive final report.

* **Interactive Web Interface**: A user-friendly Streamlit application for uploading contracts and visualizing detailed analysis reports.

* **Risk Scoring**: Provides an overall risk score for the contract, indicating its potential for issues.

* **Downloadable Results**: Allows users to download the full, raw JSON analysis for further inspection.

---

## Architecture

The project is structured into several Python modules, each responsible for a specific part of the contract analysis process:

├── .env                  # Environment variables (e.g., GOOGLE_API_KEY)

├── pdf_extractor.py      # Extracts text from PDF files

├── contract_structure_agent.py # AI agent for structural analysis

├── legal_framework_agent.py    # AI agent for legal compliance analysis

├── negotiation_agent.py        # AI agent for negotiation strategy analysis

├── manager_agent.py            # Orchestrates all agents and synthesizes results

└── streamlit_app.py            # The Streamlit web interface


### Module Descriptions

* **`pdf_extractor.py`**:
    This module is responsible for extracting textual content from uploaded PDF documents. It uses the `pypdf` library for robust and efficient text retrieval.

* **`contract_structure_agent.py`**:
    This AI agent analyzes the raw contract text to identify and extract its key structural elements, such as the parties involved, the contract date, the main objective, and a summary of all principal clauses.

* **`legal_framework_agent.py`**:
    This agent focuses on identifying potential legal risks, highlighting problematic or missing clauses, and checking for non-conformities with general legal frameworks (e.g., contract law, labor law). It also provides actionable recommendations for improving legal compliance.

* **`negotiation_agent.py`**:
    This agent approaches the contract from a strategic negotiation perspective. It uncovers weaknesses in the current terms, identifies opportunities for improvement for the represented party, points out unbalanced clauses, suggests reformulations, and prioritizes key negotiation points.

* **`manager_agent.py`**:
    The central orchestrator of the entire analysis pipeline. The Manager Agent coordinates the execution of the `ContractStructureAgent`, `LegalFrameworkAgent`, and `NegotiationAgent`. It then synthesizes their individual findings into a comprehensive final report and maintains an execution log for traceability. This agent also ensures that the final output is in English.

* **`streamlit_app.py`**:
    This is the main entry point for the user interface. Built with Streamlit, it provides a clean and interactive web application where users can upload PDF contracts, initiate the analysis, and view the structured results in a visually appealing format.

---

## Setup and Installation

Follow these steps to set up and run the AI Contract Reviewer locally:

### Prerequisites

* **Python 3.7+**: Ensure Python is installed on your system.

* **Google API Key**: You need an API key for Google's Gemini models. You can obtain one from the [Google AI Studio](https://aistudio.google.com/app/apikey).

### 1. Clone the Repository (or download files)

Ensure all the `.py` files (`pdf_extractor.py`, `contract_structure_agent.py`, `legal_framework_agent.py`, `negotiation_agent.py`, `manager_agent.py`, `streamlit_app.py`) are in the same directory.

### 2. Create a Virtual Environment (Recommended)

It's good practice to use a virtual environment to manage dependencies:

```bash
python -m venv venv
```

```bash
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
# source venv/bin/activate
```

### 3. Install Dependencies
Install all required Python libraries using pip:

```bash
pip install -r requirements.txt
```

### 4. Configure Your API Key
Create a file named .env in the root directory of your project (the same folder as your Python scripts) and add your Google API Key:

```bash
GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY_HERE"
```

## How to Run the Application

Once the setup is complete, you can run the Streamlit application from your terminal:

1.  **Navigate to your project directory**:

    ```bash
    cd path/to/your/project
    ```

2.  **Run the Streamlit app**:

    ```bash
    streamlit run streamlit_app.py
    ```

This command will open a new tab in your default web browser, displaying the AI Contract Reviewer application.

And that is it. 

### Happy Coding 💪✌️
