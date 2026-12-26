import coverage
from app import app

cov = coverage.Coverage(source=["app"])
cov.start()

try:
    app.config["TESTING"] = True
    with app.test_client() as client:
        response = client.get("/")
        print("HTTP status:", response.status_code)
        print("Response length:", len(response.data))
finally:
    cov.stop()
    cov.save()

cov.report(show_missing=True)
cov.html_report(directory="reports/app_coverage_html")
print("HTML report: reports/app_coverage_html")
