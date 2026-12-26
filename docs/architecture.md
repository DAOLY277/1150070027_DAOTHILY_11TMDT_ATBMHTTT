# Sơ do kien truc he thong DT066
```mermaid
flowchart TB
    U["Nguoi dung / Trinh duyet"]
    V["Flask - Vulnerable"]
    S["Flask - Secure"]
    DB[("MySQL Database")]
    CSV["data/test_cases.csv"]
    PY["pytest Test Suite"]
    R["reports/"]

    U --> V
    U --> S
    V -->|"SQL noi chuoi"| DB
    S -->|"SQL tham so hoa"| DB
    CSV --> PY
    PY --> V
    PY --> S
    PY --> R
```
