# GitHub and Hacker News API Analysis

## Overview
This chapter (working with APIs ) from Python Crash Course explores real-world data from public APIs using Python, focusing on **understanding API behavior, interpreting data correctly, and communicating insights responsibly**.  
It works with two different APIs — **GitHub** and **Hacker News** — to analyze popularity, discussion, and community activity through clear visualizations and structured reasoning.

Rather than treating APIs as black boxes, this project emphasizes **how to think about API data**, not just how to fetch it.

---

## APIs Used
- **GitHub REST API**  
  Used to analyze popular repositories based on metric such as stars.

- **Hacker News API**  
  Used to analyze discussion-driven metrics such as comment counts on top stories.

These APIs differ significantly in structure, making them ideal for practicing **skill transfer across systems**.

---

## What This Chapter Demonstrates
- Making reliable HTTP requests and validating API responses
- Inspecting API contracts (status codes, limits, response structure)
- Parsing nested JSON safely
- Reasoning about what metrics *actually represent* (e.g., popularity vs discussion vs activity)
- Visualizing data honestly using Plotly
- Transferring the same analytical pipeline to a different API
---

## Key Insights Explored
- Popularity metrics (stars) and engagement metrics (issues, comments) tell different stories
- High discussion volume does not always imply high popularity
- Different ecosystems (GitHub vs Hacker News) surface different kinds of signals
- Data interpretation matters as much as data collection

---

## Project Structure

├── python_repos.py # GitHub API exploration and analysis
├── hn_submissions.py # Hacker News discussion analysis
├── inspect_api_response.py # Utility script for inspecting API responses
└── README.md
