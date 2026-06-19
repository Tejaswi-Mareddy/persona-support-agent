# Persona-Adaptive Customer Support Agent

## Project Overview

This project is an AI-powered customer support agent that adapts its responses based on customer persona. The system detects user persona, retrieves relevant information from a support knowledge base, generates context-aware responses, and escalates complex cases to a human support representative.

## Features

* Persona Detection

  * Technical Expert
  * Frustrated User
  * Business Executive

* Knowledge Base Retrieval

* Adaptive Response Generation

* Human Escalation Workflow

* Human Handoff Summary

* Streamlit User Interface

## Tech Stack

* Python 3.11+
* Streamlit
* Google Gemini API
* LangChain Text Splitters
* ChromaDB
* Python Dotenv

## Architecture

User Query
→ Persona Detection
→ Knowledge Retrieval
→ Response Generation
→ Escalation Check
→ Human Handoff Summary

## Persona Detection Strategy

The system uses keyword-based classification rules to identify customer personas:

* Technical Expert:
  API, logs, configuration, authentication, debugging

* Frustrated User:
  frustrated, urgent, not working, complaint, failed

* Business Executive:
  impact, operations, revenue, business, timeline

## RAG Pipeline Design

1. Load support documents from the data folder.
2. Retrieve relevant content based on user queries.
3. Provide retrieved context to Gemini.
4. Generate grounded responses.

## Escalation Logic

Escalation occurs when:

* Billing issues are reported
* Refund requests are made
* Legal or account-sensitive issues arise
* Information is unavailable in the knowledge base

## Setup Instructions

1. Clone repository
2. Create virtual environment
3. Install dependencies

pip install -r requirements.txt

4. Create .env file

GEMINI_API_KEY=your_api_key

5. Run application

streamlit run app.py

## Example Queries

Technical Expert:
Can you explain the API authentication failure?

Frustrated User:
I have tried everything and cannot log in.

Business Executive:
How does this issue impact operations?

Escalation:
I need an immediate refund for duplicate billing.

## Known Limitations

* Basic retrieval strategy
* Limited conversation memory
* Single-user workflow

## Future Improvements

* Vector embeddings
* Multi-turn memory
* LangGraph workflow
* Analytics dashboard
* Human approval workflow
