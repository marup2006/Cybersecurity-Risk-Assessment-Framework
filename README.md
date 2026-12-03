# Cybersecurity Risk Assessment Framework for Small Businesses
**Minor Project 1 - Shaikh Md Marup Yunush Ali

## Overview
Educational Python/Streamlit prototype to assess common SME cybersecurity practices, calculate an indicative score, show risk areas, recommend safeguards, save local assessment history and export CSV.

## Features
- Business profile and eight-area security questionnaire
- Rule-based score from 0–100 and Low/Medium/High/Critical categories
- Area-wise results and Plotly chart
- Mitigation recommendations
- SQLite history and CSV export

## Run
1. Install Python 3.10+.
2. Run `pip install -r requirements.txt`.
3. Run `streamlit run app.py`.

## Scoring
Each answer is scored 0–3 (strongest to weakest). Maximum total is 24. `Risk Score = (Total points / 24) × 100`. Categories: 0–25 Low; 26–50 Medium; 51–75 High; 76–100 Critical. These are project-defined demonstration thresholds, not official NIST ratings.

## Tests
Run `python -m unittest test_risk_assessment.py -v`.

## Limitations
This self-assessment prototype does not scan networks, verify configurations, perform penetration testing or certify compliance. Results depend on user answers and are not a substitute for a professional security audit. Do not enter real passwords or confidential information.


