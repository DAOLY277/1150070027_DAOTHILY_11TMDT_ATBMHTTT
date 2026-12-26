
import csv
from pathlib import Path

import pytest

from vulnerable import app as vulnerable_app
from secure import app as secure_app


# Duong dan thu muc goc cua du an
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "data" / "test_cases.csv"


# Doc du lieu kiem thu tu file CSV
def load_test_cases():
    with open(
        CSV_FILE,
        mode="r",
        newline="",
        encoding="utf-8-sig"
    ) as file:
        reader = csv.DictReader(file)

        required_columns = {
            "test_id",
            "category",
            "input",
            "expected_vulnerable",
            "expected_secure"
        }

        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError(
                "File CSV thieu cot bat buoc"
            )

        cases = list(reader)

        for case in cases:
            if None in case:
                raise ValueError(
                    f"CSV sai dinh dang: {case}"
                )

        return cases


# Doc CSV mot lan, tao danh sach ID rieng
TEST_CASES = load_test_cases()
TEST_IDS = [case["test_id"] for case in TEST_CASES]


# Dem so san pham trong bang HTML
def count_products(response):
    html = response.get_data(as_text=True)

    return html.count("<tr>") - 1


# Tao Flask test client cho Vulnerable
@pytest.fixture
def vulnerable_client():
    vulnerable_app.config["TESTING"] = True
    return vulnerable_app.test_client()


# Tao Flask test client cho Secure
@pytest.fixture
def secure_client():
    secure_app.config["TESTING"] = True
    return secure_app.test_client()


# Kiem thu phien ban Vulnerable
@pytest.mark.parametrize(
    "case",
    TEST_CASES,
    ids=TEST_IDS
)
def test_vulnerable_csv(case, vulnerable_client):
    response = vulnerable_client.get(
        "/search",
        query_string={"q": case["input"]}
    )

    assert response.status_code == 200

    actual = count_products(response)

    expected = int(
        case["expected_vulnerable"]
    )

    assert actual == expected, (
        f"{case['test_id']} - Vulnerable: "
        f"Expected={expected}, Actual={actual}"
    )


# Kiem thu phien ban Secure
@pytest.mark.parametrize(
    "case",
    TEST_CASES,
    ids=TEST_IDS
)
def test_secure_csv(case, secure_client):
    response = secure_client.get(
        "/search",
        query_string={"q": case["input"]}
    )

    assert response.status_code == 200

    actual = count_products(response)

    expected = int(
        case["expected_secure"]
    )

    assert actual == expected, (
        f"{case['test_id']} - Secure: "
        f"Expected={expected}, Actual={actual}"
    )
