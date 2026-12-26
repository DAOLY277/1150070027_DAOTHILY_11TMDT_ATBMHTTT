
# THREAT MODEL - DT066 SECURITY PROJECT

## 1. System Overview

Application: Product Management Security Lab

Technology:
- Python 3.12
- Flask
- MySQL 8
- pytest
- OWASP WebGoat (reference environment)

Main components:
1. Web Browser
2. Flask Application
3. MySQL Database
4. Automated Security Tests

## 2. Assets

- Product information
- Database integrity
- Application availability
- Database credentials
- Security test results

## 3. Threat Actors

- Unauthenticated external user
- Malicious user submitting SQL payloads
- User attempting unauthorized data access

## 4. Attack Surface

- Product search input
- GET /search endpoint
- SQL queries
- Database connection

## 5. Main Threat: SQL Injection

Threat ID: T01

Description:
An attacker submits malicious input through
the product search field.

Vulnerability:
The vulnerable application concatenates
user input directly into SQL queries.

Potential impact:
- Unauthorized data disclosure
- Bypassing search conditions
- Database manipulation if excessive
  permissions are available

## 6. Security Controls

Control C01:
Parameterized SQL queries

Control C02:
Input validation and length limits

Control C03:
Least-privilege database user

Control C04:
Automated security testing with pytest

## 7. Experimental Results

Vulnerable version:
The tested SQL injection payload returned
5 product records.

Secure version:
The same payload returned 0 records.

Automated tests:
21 of 21 test executions passed.

Note:
Passing tests does not prove the application
is free of all vulnerabilities.

## 8. Remaining Risks

- Other SQL injection payloads
- Insufficient input validation
- Database configuration weaknesses
- Missing request rate limiting
- Sensitive information in logs

## 9. Conclusion

Parameterized queries mitigated the
demonstrated SQL injection vulnerability.

Additional input validation and broader
security testing are recommended.
## 10. CSV Dataset Analysis (EDA)

The test dataset is stored in `data/test_cases.csv`. Each row represents a test case used to evaluate the vulnerable and secure versions of the product search application.

The dataset contains the following fields:

- `test_id`: Unique identifier of a test case.
- `category`: Test category.
- `input`: Input submitted to the search endpoint.
- `expected_vulnerable`: Expected result for the vulnerable version.
- `expected_secure`: Expected result for the secure version.

Exploratory Data Analysis (EDA) includes the total number of test cases, distribution by category, input length statistics, missing required values, and expected-result distributions.

The actual statistics are generated from the CSV file and saved to `reports/csv_eda.txt`. No dataset statistics are assumed without verification.

## 11. System Architecture

The experimental system consists of a web browser, two Flask application versions, a MySQL database, a CSV test dataset, and an automated pytest test suite.

The vulnerable application runs on port 5000 and demonstrates the risks of constructing SQL statements by concatenating user input. The secure application runs on port 5001 and uses parameterized SQL queries.

Both application versions access the product database. The automated test suite reads test cases from the CSV dataset, sends test inputs to the applications, compares actual behavior with expected results, and records test outcomes in the `reports` directory.

## 12. Trust Boundaries

**TB1 – Browser-to-Application Boundary:** Search input received through the `q` parameter is untrusted and must be handled safely.

**TB2 – Application-to-Database Boundary:** User input reaches the SQL query layer. Parameterized queries are used in the secure version to prevent input from being interpreted as SQL syntax.

**TB3 – Test-to-Application Boundary:** Pytest submits controlled test inputs to the local applications and compares their responses with expected outcomes.

**TB4 – Configuration Boundary:** Database connection settings are obtained from environment variables. The `.env` file must not be included in public source control or submitted with exposed credentials.

These boundaries identify important data flows and security controls in the experimental environment. They do not imply that every possible vulnerability has been eliminated.

## 13. Scope and Limitations

This experiment focuses on SQL injection risks in the product search functionality of a local Flask/MySQL application.

The findings apply to the tested inputs, application versions, and database configuration. Passing the existing automated tests does not prove that the application is free of all vulnerabilities.

Dataset statistics and experimental results must be reported separately. Expected outcomes in the CSV file must not be confused with actual test results.
