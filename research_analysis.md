
# RESEARCH ANALYSIS - DT066

## 1. Original Research Paper

Title:
Software security in practice: knowledge and motivation

Authors:
Hala Assal, Srivathsan G. Morkonda,
Muhammad Zaid Arif, Sonia Chiasson

Journal: Journal of Cybersecurity
Year: 2025
DOI: 10.1093/cybsec/tyaf005

## 2. Research Objectives

RQ1: How do developers acquire knowledge
relating to software security?

RQ2: What motivates developers to adopt
software security practices?

## 3. Original Methodology

Research type: Qualitative study

Participants:
13 professional software developers

Data collection:
Semi-structured interviews

Analysis method:
Grounded Theory

The study used open coding, axial coding,
and selective coding to analyze interviews.

## 4. Main Findings

- Security knowledge and motivation
  are interconnected.

- Developers benefit from security
  learning within their work context.

- Collaboration and knowledge sharing
  support security learning.

- Lack of resources, support, and
  perceived responsibility can reduce
  motivation toward security.

## 5. Selected Research Adaptation

This project applies the paper's concept
of contextual security learning to a
small web application security lab.

Learning environment:
OWASP WebGoat

Application:
Python Flask and MySQL

Security scenario:
SQL Injection

Security practices:
- Vulnerability identification
- Parameterized queries
- Input validation
- Automated security testing

## 6. Technical Experiment

Baseline:
Vulnerable Flask application

Improved version:
Secure Flask application

Testing framework:
pytest

Test dataset:
8 designed test cases executed on
both application versions, plus
additional automated security tests.

Observed result:
25 out of 25 test executions passed.

This is an independently designed
technical experiment, not a direct
replication of the paper's interviews.

## 7. Research Replication Status

Original interview dataset:
Not reproduced.

Original qualitative coding:
Not reproduced.

Knowledge acquisition taxonomy:
Selected for conceptual application.

Optional follow-up:
Conduct a small interview study
using selected questions from
Appendix A, then classify responses
using the paper's taxonomy.

## 8. Limitations

- Small application with sample data
- Limited SQL Injection test cases
- No measured changes in developer
  motivation or security awareness
- No direct reproduction of the
  original interview analysis

## 9. Conclusion

The project demonstrates a practical
application of contextual security
learning through vulnerability
identification, mitigation, and testing.

It does not claim to reproduce the
original paper's qualitative findings.
