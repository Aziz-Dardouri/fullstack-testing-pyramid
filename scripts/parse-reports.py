#!/usr/bin/env python3
"""
Parse test reports from backend, frontend, and E2E tests.
Extracts test counts, coverage metrics, and failure information.
Generates a consolidated data file for evaluation.
"""

import json
import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Any
import glob


class ReportParser:
    """Parses test reports and coverage data from various sources."""

    def __init__(self, project_root: str = "."):
        self.project_root = Path(project_root)
        self.data = {
            "backend": {
                "unit_tests": {"count": 0, "failures": 0, "skipped": 0, "tests": []},
                "integration_tests": {"count": 0, "failures": 0, "skipped": 0, "tests": []},
                "coverage": {"line": 0.0, "branch": 0.0, "instruction": 0.0},
                "raw_coverage": {},
            },
            "frontend": {
                "unit_tests": {"count": 0, "failures": 0, "skipped": 0, "tests": []},
                "integration_tests": {"count": 0, "failures": 0, "skipped": 0, "tests": []},
                "e2e_tests": {"count": 0, "failures": 0, "skipped": 0, "tests": []},
                "coverage": {"line": 0.0, "branch": 0.0, "function": 0.0, "statement": 0.0},
                "raw_coverage": {},
            },
            "metadata": {
                "backend_tests_found": False,
                "frontend_tests_found": False,
                "e2e_tests_found": False,
            }
        }

    def parse_backend_junit(self) -> None:
        """Parse JUnit XML test results from backend."""
        junit_pattern = self.project_root / "backend/build/test-results/test/*.xml"
        junit_files = glob.glob(str(junit_pattern))

        if not junit_files:
            print("⚠️  No backend JUnit test results found")
            return

        print(f"📊 Found {len(junit_files)} backend test result file(s)")
        self.data["metadata"]["backend_tests_found"] = True

        for junit_file in junit_files:
            try:
                tree = ET.parse(junit_file)
                root = tree.getroot()

                # Determine if this is a unit test or integration test
                # Based on test class name patterns
                test_type = "unit_tests"
                classname = root.get("name", "")
                if "integration" in classname.lower():
                    test_type = "integration_tests"

                tests = int(root.get("tests", 0))
                failures = int(root.get("failures", 0))
                skipped = int(root.get("skipped", 0))

                self.data["backend"][test_type]["count"] += tests
                self.data["backend"][test_type]["failures"] += failures
                self.data["backend"][test_type]["skipped"] += skipped

                # Extract individual test cases
                for testcase in root.findall("testcase"):
                    test_info = {
                        "name": testcase.get("name", ""),
                        "classname": testcase.get("classname", ""),
                        "time": float(testcase.get("time", 0)),
                        "status": "passed"
                    }

                    if testcase.find("failure") is not None:
                        test_info["status"] = "failed"
                        failure = testcase.find("failure")
                        test_info["failure_message"] = failure.get("message", "")
                    elif testcase.find("skipped") is not None:
                        test_info["status"] = "skipped"

                    self.data["backend"][test_type]["tests"].append(test_info)

            except Exception as e:
                print(f"❌ Error parsing {junit_file}: {e}")

        total_backend = (
            self.data["backend"]["unit_tests"]["count"] +
            self.data["backend"]["integration_tests"]["count"]
        )
        total_failures = (
            self.data["backend"]["unit_tests"]["failures"] +
            self.data["backend"]["integration_tests"]["failures"]
        )
        print(f"   Backend: {total_backend} tests, {total_failures} failures")

    def parse_backend_jacoco(self) -> None:
        """Parse JaCoCo XML coverage report from backend."""
        jacoco_file = self.project_root / "backend/build/reports/jacoco/test/jacocoTestReport.xml"

        if not jacoco_file.exists():
            print("⚠️  No backend JaCoCo coverage report found")
            return

        print("📈 Parsing backend coverage report...")

        try:
            tree = ET.parse(jacoco_file)
            root = tree.getroot()

            # Find the overall counter elements
            counters = {}
            for counter in root.findall(".//counter"):
                counter_type = counter.get("type")
                missed = int(counter.get("missed", 0))
                covered = int(counter.get("covered", 0))
                total = missed + covered
                percentage = (covered / total * 100) if total > 0 else 0

                counters[counter_type.lower()] = {
                    "missed": missed,
                    "covered": covered,
                    "total": total,
                    "percentage": round(percentage, 2)
                }

            self.data["backend"]["raw_coverage"] = counters

            # Extract key metrics
            if "line" in counters:
                self.data["backend"]["coverage"]["line"] = counters["line"]["percentage"]
            if "branch" in counters:
                self.data["backend"]["coverage"]["branch"] = counters["branch"]["percentage"]
            if "instruction" in counters:
                self.data["backend"]["coverage"]["instruction"] = counters["instruction"]["percentage"]

            print(f"   Line: {self.data['backend']['coverage']['line']:.1f}%, "
                  f"Branch: {self.data['backend']['coverage']['branch']:.1f}%")

        except Exception as e:
            print(f"❌ Error parsing JaCoCo report: {e}")

    def parse_frontend_junit(self) -> None:
        """Parse Jest JUnit XML test results from frontend."""
        junit_file = self.project_root / "frontend/test-results/junit.xml"

        if not junit_file.exists():
            print("⚠️  No frontend JUnit test results found")
            return

        print("📊 Parsing frontend test results...")
        self.data["metadata"]["frontend_tests_found"] = True

        try:
            tree = ET.parse(junit_file)
            root = tree.getroot()

            # Jest outputs testsuites as the root
            for testsuite in root.findall(".//testsuite"):
                suite_name = testsuite.get("name", "")
                tests = int(testsuite.get("tests", 0))
                failures = int(testsuite.get("failures", 0))
                skipped = int(testsuite.get("skipped", 0))

                # Categorize tests based on path
                test_type = "unit_tests"
                if "integration" in suite_name.lower():
                    test_type = "integration_tests"

                self.data["frontend"][test_type]["count"] += tests
                self.data["frontend"][test_type]["failures"] += failures
                self.data["frontend"][test_type]["skipped"] += skipped

                # Extract individual test cases
                for testcase in testsuite.findall("testcase"):
                    test_info = {
                        "name": testcase.get("name", ""),
                        "classname": testcase.get("classname", ""),
                        "time": float(testcase.get("time", 0)),
                        "status": "passed"
                    }

                    if testcase.find("failure") is not None:
                        test_info["status"] = "failed"
                        failure = testcase.find("failure")
                        test_info["failure_message"] = failure.text or ""
                    elif testcase.find("skipped") is not None:
                        test_info["status"] = "skipped"

                    self.data["frontend"][test_type]["tests"].append(test_info)

            total_frontend = (
                self.data["frontend"]["unit_tests"]["count"] +
                self.data["frontend"]["integration_tests"]["count"]
            )
            total_failures = (
                self.data["frontend"]["unit_tests"]["failures"] +
                self.data["frontend"]["integration_tests"]["failures"]
            )
            print(f"   Frontend: {total_frontend} tests, {total_failures} failures")

        except Exception as e:
            print(f"❌ Error parsing frontend JUnit report: {e}")

    def parse_frontend_coverage(self) -> None:
        """Parse Jest coverage report from frontend."""
        coverage_file = self.project_root / "frontend/coverage/coverage-summary.json"

        if not coverage_file.exists():
            print("⚠️  No frontend coverage report found")
            return

        print("📈 Parsing frontend coverage report...")

        try:
            with open(coverage_file, "r") as f:
                coverage_data = json.load(f)

            total = coverage_data.get("total", {})
            self.data["frontend"]["raw_coverage"] = total

            self.data["frontend"]["coverage"]["line"] = total.get("lines", {}).get("pct", 0)
            self.data["frontend"]["coverage"]["branch"] = total.get("branches", {}).get("pct", 0)
            self.data["frontend"]["coverage"]["function"] = total.get("functions", {}).get("pct", 0)
            self.data["frontend"]["coverage"]["statement"] = total.get("statements", {}).get("pct", 0)

            print(f"   Line: {self.data['frontend']['coverage']['line']:.1f}%, "
                  f"Branch: {self.data['frontend']['coverage']['branch']:.1f}%")

        except Exception as e:
            print(f"❌ Error parsing frontend coverage: {e}")

    def parse_e2e_results(self) -> None:
        """Parse Playwright E2E test results."""
        # Playwright can output results in multiple formats
        # Try to find JSON results first
        results_file = self.project_root / "frontend/test-results/results.json"
        
        # Alternative: Parse from playwright-report directory
        alt_results_file = self.project_root / "frontend/playwright-report/results.json"

        # Use whichever file exists
        if not results_file.exists() and alt_results_file.exists():
            results_file = alt_results_file

        if results_file.exists():
            print("📊 Parsing E2E test results...")
            self.data["metadata"]["e2e_tests_found"] = True

            try:
                with open(results_file, "r") as f:
                    e2e_data = json.load(f)

                # Use a dictionary to deduplicate tests by spec ID or title
                # Tests run on multiple browsers should only be counted once
                unique_tests = {}

                # Playwright results structure varies, handle different formats
                if "suites" in e2e_data:
                    for suite in e2e_data.get("suites", []):
                        self._parse_suite_specs(suite, unique_tests)

                # Convert unique tests to list and update counts
                for test_id, test_info in unique_tests.items():
                    self.data["frontend"]["e2e_tests"]["tests"].append(test_info)
                    self.data["frontend"]["e2e_tests"]["count"] += 1
                    
                    if test_info["status"] == "failed":
                        self.data["frontend"]["e2e_tests"]["failures"] += 1
                    elif test_info["status"] == "skipped":
                        self.data["frontend"]["e2e_tests"]["skipped"] += 1

                print(f"   E2E: {self.data['frontend']['e2e_tests']['count']} unique tests, "
                      f"{self.data['frontend']['e2e_tests']['failures']} failures")

            except Exception as e:
                print(f"❌ Error parsing E2E results: {e}")
        else:
            print("⚠️  No E2E test results found")

    def _parse_suite_specs(self, suite: Dict[str, Any], unique_tests: Dict[str, Any]) -> None:
        """Recursively parse suite specs and nested suites."""
        # Parse specs in this suite
        for spec in suite.get("specs", []):
            spec_id = spec.get("id", "")
            spec_title = spec.get("title", "")
            
            # Use spec title + file location as unique key (without browser info)
            # This groups the same test across different browsers
            test_key = f"{spec.get('file', '')}:{spec.get('line', 0)}:{spec_title}"
            
            if test_key not in unique_tests:
                # Initialize with first occurrence
                unique_tests[test_key] = {
                    "name": spec_title,
                    "file": spec.get("file", ""),
                    "line": spec.get("line", 0),
                    "status": "passed",  # Default, will be updated if any failure found
                    "ok": spec.get("ok", True),
                    "browsers": []
                }
            
            # Process all test runs (across browsers)
            for test in spec.get("tests", []):
                browser = test.get("projectName", "unknown")
                unique_tests[test_key]["browsers"].append(browser)
                
                # If any browser fails, mark the test as failed
                test_status = test.get("status", "unknown")
                if test_status == "unexpected":
                    unique_tests[test_key]["status"] = "failed"
                elif test_status == "skipped" and unique_tests[test_key]["status"] != "failed":
                    unique_tests[test_key]["status"] = "skipped"
                    
                # Also check results array for actual status
                for result in test.get("results", []):
                    result_status = result.get("status", "passed")
                    if result_status == "failed":
                        unique_tests[test_key]["status"] = "failed"
                    elif result_status == "skipped" and unique_tests[test_key]["status"] != "failed":
                        unique_tests[test_key]["status"] = "skipped"
        
        # Recursively parse nested suites
        for nested_suite in suite.get("suites", []):
            self._parse_suite_specs(nested_suite, unique_tests)

    def save_results(self, output_file: str = "test-results/parsed-data.json") -> None:
        """Save parsed data to JSON file."""
        output_path = self.project_root / output_file
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, "w") as f:
            json.dump(self.data, f, indent=2)

        print(f"\n✅ Parsed data saved to {output_file}")

    def print_summary(self) -> None:
        """Print a summary of parsed data."""
        print("\n" + "=" * 60)
        print("TEST REPORT SUMMARY")
        print("=" * 60)

        # Backend summary
        backend_total = (
            self.data["backend"]["unit_tests"]["count"] +
            self.data["backend"]["integration_tests"]["count"]
        )
        backend_failures = (
            self.data["backend"]["unit_tests"]["failures"] +
            self.data["backend"]["integration_tests"]["failures"]
        )

        print(f"\n📦 BACKEND:")
        print(f"  Unit Tests:        {self.data['backend']['unit_tests']['count']}")
        print(f"  Integration Tests: {self.data['backend']['integration_tests']['count']}")
        print(f"  Total Tests:       {backend_total}")
        print(f"  Failures:          {backend_failures}")
        print(f"  Line Coverage:     {self.data['backend']['coverage']['line']:.1f}%")
        print(f"  Branch Coverage:   {self.data['backend']['coverage']['branch']:.1f}%")

        # Frontend summary
        frontend_total = (
            self.data["frontend"]["unit_tests"]["count"] +
            self.data["frontend"]["integration_tests"]["count"]
        )
        frontend_failures = (
            self.data["frontend"]["unit_tests"]["failures"] +
            self.data["frontend"]["integration_tests"]["failures"]
        )

        print(f"\n🎨 FRONTEND:")
        print(f"  Unit Tests:        {self.data['frontend']['unit_tests']['count']}")
        print(f"  Integration Tests: {self.data['frontend']['integration_tests']['count']}")
        print(f"  E2E Tests:         {self.data['frontend']['e2e_tests']['count']}")
        print(f"  Total Tests:       {frontend_total + self.data['frontend']['e2e_tests']['count']}")
        print(f"  Failures:          {frontend_failures + self.data['frontend']['e2e_tests']['failures']}")
        print(f"  Line Coverage:     {self.data['frontend']['coverage']['line']:.1f}%")
        print(f"  Branch Coverage:   {self.data['frontend']['coverage']['branch']:.1f}%")

        print("\n" + "=" * 60)


def main():
    """Main entry point."""
    print("🔍 Parsing test reports...\n")

    parser = ReportParser()

    # Parse all reports
    parser.parse_backend_junit()
    parser.parse_backend_jacoco()
    parser.parse_frontend_junit()
    parser.parse_frontend_coverage()
    parser.parse_e2e_results()

    # Save and summarize
    parser.save_results()
    parser.print_summary()

    return 0


if __name__ == "__main__":
    sys.exit(main())

