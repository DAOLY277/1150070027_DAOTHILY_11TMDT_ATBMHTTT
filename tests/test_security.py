
import pytest

from vulnerable import app as vulnerable_app
from secure import app as secure_app


@pytest.fixture
def vulnerable_client():
    vulnerable_app.config["TESTING"] = True
    return vulnerable_app.test_client()


@pytest.fixture
def secure_client():
    secure_app.config["TESTING"] = True
    return secure_app.test_client()


def count_products(response):
    html = response.get_data(as_text=True)
    return html.count("<tr>") - 1


def test_01_vulnerable_normal(vulnerable_client):
    response = vulnerable_client.get(
        "/search", query_string={"q": "Dell"}
    )

    assert response.status_code == 200
    assert count_products(response) == 1


def test_02_secure_normal(secure_client):
    response = secure_client.get(
        "/search", query_string={"q": "Dell"}
    )

    assert response.status_code == 200
    assert count_products(response) == 1


def test_03_detect_sql_injection(vulnerable_client):
    payload = "' OR 1=1 -- "

    response = vulnerable_client.get(
        "/search", query_string={"q": payload}
    )

    assert response.status_code == 200
    assert count_products(response) == 5


def test_04_secure_blocks_injection(secure_client):
    payload = "' OR 1=1 -- "

    response = secure_client.get(
        "/search", query_string={"q": payload}
    )

    assert response.status_code == 200
    assert count_products(response) == 0


def test_05_compare_versions(
    vulnerable_client, secure_client
):
    payload = "' OR 1=1 -- "

    vulnerable_response = vulnerable_client.get(
        "/search", query_string={"q": payload}
    )

    secure_response = secure_client.get(
        "/search", query_string={"q": payload}
    )

    assert count_products(vulnerable_response) == 5
    assert count_products(secure_response) == 0

def test_06_secure_input_validation(secure_client):
    long_input = "A" * 101

    response = secure_client.get(
        "/search",
        query_string={"q": long_input}
    )

    assert response.status_code == 400
    assert b"Input too long" in response.data

import pytest


@pytest.mark.parametrize(
    "length, expected_status",
    [
        (99, 200),
        (100, 200),
        (101, 400),
    ]
)
def test_07_secure_input_boundaries(
    secure_client, length, expected_status
):
    keyword = "A" * length

    response = secure_client.get(
        "/search",
        query_string={"q": keyword}
    )

    assert response.status_code == expected_status

    if length > 100:
        assert b"Input too long" in response.data
