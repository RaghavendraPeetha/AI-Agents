# Text-to-SQL Deepagent

## Overview

This project is an AI-powered Text-to-SQL Agent that converts natural language business questions into SQL queries and generates business-friendly insights from a SQLite database.

The agent follows a secure workflow that includes schema exploration, SQL safety validation, query execution, and answer formatting.

## Features

* Natural Language to SQL Conversion
* Schema Exploration
* SQL Safety Validation
* Read-Only Database Access
* Business-Oriented Answer Formatting
* SQLite Database Integration
* Agent-Based Architecture using DeepAgents/LangGraph

## Architecture

User Question
→ Schema Exploration
→ SQL Generation
→ SQL Safety Validation
→ SQLite Query Execution
→ Business Answer Formatting
→ Final Insight

## Database

The project uses a local SQLite database containing:

* Customers
* Products
* Orders
* Order Items

## Example Questions

* What are the top-selling products?
* Which customer generated the highest revenue?
* What is the total revenue?
* Show revenue by product category.

## Skills Implemented

### Schema Exploration

Analyzes database structure and identifies relevant tables and columns.

### SQL Safety

Validates generated SQL and restricts execution to read-only queries.

### Business Answer Formatting

Transforms SQL output into business-friendly explanations.

## Technologies Used

* Python
* SQLite
* DeepAgents
* LangGraph
* LangChain

## Future Improvements

* Multi-database support
* RAG-based documentation retrieval
* Dashboard integration
* Role-Based Access Control (RBAC)

## Project Outcome

Built a secure AI agent capable of converting business questions into SQL queries while enforcing query safety and generating understandable business insights.
