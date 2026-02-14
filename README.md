# AI-URL-Risk-Analyzer

A simple Python-based tool that analyzes a URL and assigns a risk score based on common phishing indicators.

## Overview

This project checks a given URL for patterns that are often associated with phishing attacks, including:

- Use of an IP address instead of a proper domain name  
- Suspicious keywords such as `login`, `verify`, `update`, `secure`, `bank`, `account`  
- Excessive number of subdomains  

Based on these checks, the script calculates a risk score and classifies the URL as:

- LOW RISK  
- MEDIUM RISK  
- HIGH RISK  

## Purpose

This project was built to understand how basic rule-based detection systems work in cybersecurity. It simulates how automated tools evaluate potentially malicious URLs using pattern analysis and weighted scoring.

Although it is not a machine learning model, the structure follows a simplified risk scoring and classification approach used in security systems.

## Technologies Used

- Python  
- Regular Expressions (`re` module)

## How to Run

1. Make sure Python is installed.
2. Open a terminal in the project folder.
3. Run:

   python url_risk_analyzer.py

4. Enter a URL when prompted.

## Example

Input:
http://192.168.0.1/login

Output:
Risk Score: 40  
Risk Level: MEDIUM RISK
