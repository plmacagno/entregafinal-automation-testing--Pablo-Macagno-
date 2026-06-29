import pytest

@pytest.fixture
def post_data():
    return {
        "title": "Primer Posteo",
        "body": "Contenido del Primer Posteo",
        "userId": 1
    }

@pytest.fixture
def user_data():
    return {
        "name":"Pablo",
        "username":"pmac",
        "email": "pmac@gmail.com"
    }


def pytest_html_report_title(report):
    report.title = "API JSONPLACEHOLDER - POST (TRABAJO FINAL)"