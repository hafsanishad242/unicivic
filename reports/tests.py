from django.test import TestCase
from .models import IssueReport

class IssueReportTest(TestCase):
    def test_create_issue_report(self):
        report = IssueReport.objects.create(
            location="Test Location",
            category="road",
            description="Test description"
        )
        self.assertEqual(report.location, "Test Location")
