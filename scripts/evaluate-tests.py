#!/usr/bin/env python3
"""
Evaluate student test submissions based on parsed test data.
Implements scoring algorithm and determines pass/fail status.
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, Any


class TestEvaluator:
    """Evaluates test submissions and calculates scores."""

    # Scoring configuration
    BACKEND_UNIT_TEST_POINTS = 15
    BACKEND_INTEGRATION_TEST_POINTS = 10
    BACKEND_COVERAGE_POINTS = 15
    
    FRONTEND_UNIT_TEST_POINTS = 15
    FRONTEND_INTEGRATION_TEST_POINTS = 10
    FRONTEND_E2E_TEST_POINTS = 10
    FRONTEND_COVERAGE_POINTS = 15
    
    QUALITY_POINTS = 10
    
    TOTAL_POINTS = 100
    PASS_THRESHOLD = 50
    COVERAGE_THRESHOLD = 40  # Minimum 40% overall coverage required to pass

    # Test count thresholds for full points
    BACKEND_UNIT_MIN = 8
    BACKEND_UNIT_MAX = 20
    BACKEND_INTEGRATION_MIN = 5
    BACKEND_INTEGRATION_MAX = 15
    
    FRONTEND_UNIT_MIN = 8
    FRONTEND_UNIT_MAX = 20
    FRONTEND_INTEGRATION_MIN = 3
    FRONTEND_INTEGRATION_MAX = 8
    FRONTEND_E2E_MIN = 5
    FRONTEND_E2E_MAX = 10

    # Coverage thresholds
    TARGET_LINE_COVERAGE = 70.0
    TARGET_BRANCH_COVERAGE = 60.0

    def __init__(self, data_file: str = "test-results/parsed-data.json"):
        self.data_file = Path(data_file)
        self.data = self._load_data()
        self.scores = {}
        self.total_score = 0
        self.passing = False
        self.feedback = []

    def _load_data(self) -> Dict[str, Any]:
        """Load parsed test data."""
        if not self.data_file.exists():
            print(f"❌ Error: Parsed data file not found: {self.data_file}")
            sys.exit(1)

        with open(self.data_file, "r") as f:
            return json.load(f)

    def _calculate_test_score(
        self, count: int, min_threshold: int, max_threshold: int, max_points: float
    ) -> float:
        """
        Calculate score based on test count.
        Linear scaling from min to max threshold.
        """
        if count <= 0:
            return 0.0
        if count >= max_threshold:
            return max_points
        if count < min_threshold:
            # Partial credit for some tests
            return (count / min_threshold) * (max_points * 0.5)
        
        # Linear interpolation between min and max
        ratio = (count - min_threshold) / (max_threshold - min_threshold)
        return (0.5 + ratio * 0.5) * max_points

    def _calculate_coverage_score(
        self, line_coverage: float, branch_coverage: float, max_points: float
    ) -> float:
        """
        Calculate score based on coverage metrics.
        70% line coverage and 60% branch coverage give full points.
        """
        if line_coverage <= 0 and branch_coverage <= 0:
            return 0.0

        # Weight line coverage more heavily (60%) than branch coverage (40%)
        line_score = min(line_coverage / self.TARGET_LINE_COVERAGE, 1.0) * 0.6
        branch_score = min(branch_coverage / self.TARGET_BRANCH_COVERAGE, 1.0) * 0.4

        return (line_score + branch_score) * max_points

    def evaluate_backend(self) -> Dict[str, Any]:
        """Evaluate backend tests and coverage."""
        backend = self.data["backend"]
        
        # Only count passing tests (exclude failures and skipped tests)
        unit_count = backend["unit_tests"]["count"]
        unit_failures = backend["unit_tests"]["failures"]
        unit_skipped = backend["unit_tests"].get("skipped", 0)
        unit_passing = max(0, unit_count - unit_failures - unit_skipped)
        
        integration_count = backend["integration_tests"]["count"]
        integration_failures = backend["integration_tests"]["failures"]
        integration_skipped = backend["integration_tests"].get("skipped", 0)
        integration_passing = max(0, integration_count - integration_failures - integration_skipped)
        
        line_coverage = backend["coverage"]["line"]
        branch_coverage = backend["coverage"]["branch"]

        # Calculate scores using only passing tests
        unit_score = self._calculate_test_score(
            unit_passing,
            self.BACKEND_UNIT_MIN,
            self.BACKEND_UNIT_MAX,
            self.BACKEND_UNIT_TEST_POINTS
        )

        integration_score = self._calculate_test_score(
            integration_passing,
            self.BACKEND_INTEGRATION_MIN,
            self.BACKEND_INTEGRATION_MAX,
            self.BACKEND_INTEGRATION_TEST_POINTS
        )

        coverage_score = self._calculate_coverage_score(
            line_coverage,
            branch_coverage,
            self.BACKEND_COVERAGE_POINTS
        )

        total = unit_score + integration_score + coverage_score

        result = {
            "unit_tests": {
                "count": unit_count,
                "passing": unit_passing,
                "failures": unit_failures,
                "skipped": unit_skipped,
                "score": round(unit_score, 2),
                "max_score": self.BACKEND_UNIT_TEST_POINTS,
            },
            "integration_tests": {
                "count": integration_count,
                "passing": integration_passing,
                "failures": integration_failures,
                "skipped": integration_skipped,
                "score": round(integration_score, 2),
                "max_score": self.BACKEND_INTEGRATION_TEST_POINTS,
            },
            "coverage": {
                "line": round(line_coverage, 2),
                "branch": round(branch_coverage, 2),
                "score": round(coverage_score, 2),
                "max_score": self.BACKEND_COVERAGE_POINTS,
            },
            "total_score": round(total, 2),
            "max_score": self.BACKEND_UNIT_TEST_POINTS + self.BACKEND_INTEGRATION_TEST_POINTS + self.BACKEND_COVERAGE_POINTS,
        }

        # Generate feedback
        if unit_passing < self.BACKEND_UNIT_MIN:
            self.feedback.append(
                f"⚠️  Backend unit tests: {unit_passing} passing/{self.BACKEND_UNIT_MIN} minimum. "
                f"Add more tests for Task model and TaskService."
            )
        if integration_passing < self.BACKEND_INTEGRATION_MIN:
            self.feedback.append(
                f"⚠️  Backend integration tests: {integration_passing} passing/{self.BACKEND_INTEGRATION_MIN} minimum. "
                f"Add tests for Repository and Controller."
            )
        if line_coverage < self.TARGET_LINE_COVERAGE:
            self.feedback.append(
                f"⚠️  Backend line coverage: {line_coverage:.1f}%/{self.TARGET_LINE_COVERAGE:.0f}% target. "
                f"Increase test coverage."
            )

        return result

    def evaluate_frontend(self) -> Dict[str, Any]:
        """Evaluate frontend tests and coverage."""
        frontend = self.data["frontend"]
        
        # Only count passing tests (exclude failures and skipped tests)
        unit_count = frontend["unit_tests"]["count"]
        unit_failures = frontend["unit_tests"]["failures"]
        unit_skipped = frontend["unit_tests"].get("skipped", 0)
        unit_passing = max(0, unit_count - unit_failures - unit_skipped)
        
        integration_count = frontend["integration_tests"]["count"]
        integration_failures = frontend["integration_tests"]["failures"]
        integration_skipped = frontend["integration_tests"].get("skipped", 0)
        integration_passing = max(0, integration_count - integration_failures - integration_skipped)
        
        e2e_count = frontend["e2e_tests"]["count"]
        e2e_failures = frontend["e2e_tests"]["failures"]
        e2e_skipped = frontend["e2e_tests"].get("skipped", 0)
        e2e_passing = max(0, e2e_count - e2e_failures - e2e_skipped)
        
        line_coverage = frontend["coverage"]["line"]
        branch_coverage = frontend["coverage"]["branch"]

        # Calculate scores using only passing tests
        unit_score = self._calculate_test_score(
            unit_passing,
            self.FRONTEND_UNIT_MIN,
            self.FRONTEND_UNIT_MAX,
            self.FRONTEND_UNIT_TEST_POINTS
        )

        integration_score = self._calculate_test_score(
            integration_passing,
            self.FRONTEND_INTEGRATION_MIN,
            self.FRONTEND_INTEGRATION_MAX,
            self.FRONTEND_INTEGRATION_TEST_POINTS
        )

        e2e_score = self._calculate_test_score(
            e2e_passing,
            self.FRONTEND_E2E_MIN,
            self.FRONTEND_E2E_MAX,
            self.FRONTEND_E2E_TEST_POINTS
        )

        coverage_score = self._calculate_coverage_score(
            line_coverage,
            branch_coverage,
            self.FRONTEND_COVERAGE_POINTS
        )

        total = unit_score + integration_score + e2e_score + coverage_score

        result = {
            "unit_tests": {
                "count": unit_count,
                "passing": unit_passing,
                "failures": unit_failures,
                "skipped": unit_skipped,
                "score": round(unit_score, 2),
                "max_score": self.FRONTEND_UNIT_TEST_POINTS,
            },
            "integration_tests": {
                "count": integration_count,
                "passing": integration_passing,
                "failures": integration_failures,
                "skipped": integration_skipped,
                "score": round(integration_score, 2),
                "max_score": self.FRONTEND_INTEGRATION_TEST_POINTS,
            },
            "e2e_tests": {
                "count": e2e_count,
                "passing": e2e_passing,
                "failures": e2e_failures,
                "skipped": e2e_skipped,
                "score": round(e2e_score, 2),
                "max_score": self.FRONTEND_E2E_TEST_POINTS,
            },
            "coverage": {
                "line": round(line_coverage, 2),
                "branch": round(branch_coverage, 2),
                "score": round(coverage_score, 2),
                "max_score": self.FRONTEND_COVERAGE_POINTS,
            },
            "total_score": round(total, 2),
            "max_score": (
                self.FRONTEND_UNIT_TEST_POINTS +
                self.FRONTEND_INTEGRATION_TEST_POINTS +
                self.FRONTEND_E2E_TEST_POINTS +
                self.FRONTEND_COVERAGE_POINTS
            ),
        }

        # Generate feedback
        if unit_passing < self.FRONTEND_UNIT_MIN:
            self.feedback.append(
                f"⚠️  Frontend unit tests: {unit_passing} passing/{self.FRONTEND_UNIT_MIN} minimum. "
                f"Add tests for components and services."
            )
        if integration_passing < self.FRONTEND_INTEGRATION_MIN:
            self.feedback.append(
                f"⚠️  Frontend integration tests: {integration_passing} passing/{self.FRONTEND_INTEGRATION_MIN} minimum. "
                f"Add App component integration tests."
            )
        if e2e_passing < self.FRONTEND_E2E_MIN:
            self.feedback.append(
                f"⚠️  E2E tests: {e2e_passing} passing/{self.FRONTEND_E2E_MIN} minimum. "
                f"Add end-to-end workflow tests."
            )
        if line_coverage < self.TARGET_LINE_COVERAGE:
            self.feedback.append(
                f"⚠️  Frontend line coverage: {line_coverage:.1f}%/{self.TARGET_LINE_COVERAGE:.0f}% target. "
                f"Increase test coverage."
            )

        return result

    def evaluate_quality(self) -> Dict[str, Any]:
        """Evaluate test quality based on failures."""
        backend = self.data["backend"]
        frontend = self.data["frontend"]

        total_failures = (
            backend["unit_tests"]["failures"] +
            backend["integration_tests"]["failures"] +
            frontend["unit_tests"]["failures"] +
            frontend["integration_tests"]["failures"] +
            frontend["e2e_tests"]["failures"]
        )

        # Quality scoring
        passing_score = 10.0
        if total_failures > 0:
            # Deduct points for failures
            failure_penalty = min(total_failures * 2, 10)
            passing_score -= failure_penalty
            self.feedback.append(
                f"❌ {total_failures} test(s) failing. All tests must pass for full quality points."
            )

        quality_score = passing_score

        return {
            "all_tests_passing": {
                "failures": total_failures,
                "score": round(passing_score, 2),
                "max_score": 10,
            },
            "total_score": round(quality_score, 2),
            "max_score": self.QUALITY_POINTS,
        }

    def _calculate_overall_coverage(self, backend_scores: Dict[str, Any], frontend_scores: Dict[str, Any]) -> float:
        """
        Calculate overall coverage as weighted average of backend and frontend.
        Backend and frontend are weighted equally (50/50).
        """
        backend_coverage = backend_scores["coverage"]["line"]
        frontend_coverage = frontend_scores["coverage"]["line"]
        
        # Equal weighting: 50% backend, 50% frontend
        overall_coverage = (backend_coverage + frontend_coverage) / 2
        return round(overall_coverage, 2)

    def evaluate(self) -> Dict[str, Any]:
        """Run complete evaluation."""
        print("🔍 Evaluating submission...\n")

        backend_scores = self.evaluate_backend()
        frontend_scores = self.evaluate_frontend()
        quality_scores = self.evaluate_quality()

        self.total_score = (
            backend_scores["total_score"] +
            frontend_scores["total_score"] +
            quality_scores["total_score"]
        )

        # Calculate overall coverage
        overall_coverage = self._calculate_overall_coverage(backend_scores, frontend_scores)

        # Pass requires BOTH conditions: score >= 50 AND coverage >= 40%
        score_passed = self.total_score >= self.PASS_THRESHOLD
        coverage_passed = overall_coverage >= self.COVERAGE_THRESHOLD
        self.passing = score_passed and coverage_passed
        
        # Add feedback if coverage threshold not met
        if not coverage_passed:
            self.feedback.insert(0, 
                f"❌ Overall coverage: {overall_coverage:.1f}%/{self.COVERAGE_THRESHOLD:.0f}% minimum required. "
                f"You must achieve at least {self.COVERAGE_THRESHOLD}% coverage to pass."
            )

        # Build summary
        summary = {
            "score": round(self.total_score, 2),
            "max_score": self.TOTAL_POINTS,
            "overall_coverage": overall_coverage,
            "coverage_threshold": self.COVERAGE_THRESHOLD,
            "passing": self.passing,
            "pass_threshold": self.PASS_THRESHOLD,
            "score_passed": score_passed,
            "coverage_passed": coverage_passed,
            "breakdown": {
                "backend": backend_scores,
                "frontend": frontend_scores,
                "quality": quality_scores,
            },
            "feedback": self.feedback,
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "ci_job_url": os.getenv("CI_JOB_URL", ""),
            "ci_pipeline_url": os.getenv("CI_PIPELINE_URL", ""),
            "gitlab_user": os.getenv("GITLAB_USER_LOGIN", ""),
        }

        return summary

    def save_results(self, output_file: str = "test-results/summary.json") -> None:
        """Save evaluation results to JSON."""
        summary = self.evaluate()
        
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, "w") as f:
            json.dump(summary, f, indent=2)

        # Also create a .env file for GitLab CI variables
        env_file = output_path.parent / "score.env"
        with open(env_file, "w") as f:
            f.write(f"TEST_SCORE={summary['score']}\n")
            f.write(f"OVERALL_COVERAGE={summary['overall_coverage']}\n")
            f.write(f"TEST_PASSING={'true' if summary['passing'] else 'false'}\n")
            f.write(f"SCORE_PASSED={'true' if summary['score_passed'] else 'false'}\n")
            f.write(f"COVERAGE_PASSED={'true' if summary['coverage_passed'] else 'false'}\n")
            f.write(f"BACKEND_SCORE={summary['breakdown']['backend']['total_score']}\n")
            f.write(f"FRONTEND_SCORE={summary['breakdown']['frontend']['total_score']}\n")
            f.write(f"QUALITY_SCORE={summary['breakdown']['quality']['total_score']}\n")

        print(f"\n✅ Evaluation results saved to {output_file}")
        return summary

    def print_summary(self, summary: Dict[str, Any]) -> None:
        """Print evaluation summary."""
        print("\n" + "=" * 60)
        print("EVALUATION SUMMARY")
        print("=" * 60)

        backend = summary["breakdown"]["backend"]
        frontend = summary["breakdown"]["frontend"]
        quality = summary["breakdown"]["quality"]

        print(f"\n📦 BACKEND ({backend['total_score']:.1f}/{backend['max_score']} points)")
        print(f"  Unit Tests:        {backend['unit_tests']['passing']}/{backend['unit_tests']['count']} passing, "
              f"{backend['unit_tests']['score']:.1f}/{backend['unit_tests']['max_score']} pts")
        print(f"  Integration Tests: {backend['integration_tests']['passing']}/{backend['integration_tests']['count']} passing, "
              f"{backend['integration_tests']['score']:.1f}/{backend['integration_tests']['max_score']} pts")
        print(f"  Coverage:          {backend['coverage']['line']:.1f}% line, "
              f"{backend['coverage']['score']:.1f}/{backend['coverage']['max_score']} pts")

        print(f"\n🎨 FRONTEND ({frontend['total_score']:.1f}/{frontend['max_score']} points)")
        print(f"  Unit Tests:        {frontend['unit_tests']['passing']}/{frontend['unit_tests']['count']} passing, "
              f"{frontend['unit_tests']['score']:.1f}/{frontend['unit_tests']['max_score']} pts")
        print(f"  Integration Tests: {frontend['integration_tests']['passing']}/{frontend['integration_tests']['count']} passing, "
              f"{frontend['integration_tests']['score']:.1f}/{frontend['integration_tests']['max_score']} pts")
        print(f"  E2E Tests:         {frontend['e2e_tests']['passing']}/{frontend['e2e_tests']['count']} passing, "
              f"{frontend['e2e_tests']['score']:.1f}/{frontend['e2e_tests']['max_score']} pts")
        print(f"  Coverage:          {frontend['coverage']['line']:.1f}% line, "
              f"{frontend['coverage']['score']:.1f}/{frontend['coverage']['max_score']} pts")

        print(f"\n✨ QUALITY ({quality['total_score']:.1f}/{quality['max_score']} points)")
        print(f"  Test Passing:      {quality['all_tests_passing']['score']:.1f}/{quality['all_tests_passing']['max_score']} pts")

        print(f"\n" + "=" * 60)
        print(f"TOTAL SCORE:      {summary['score']:.1f}/{summary['max_score']} points")
        print(f"OVERALL COVERAGE: {summary['overall_coverage']:.1f}%")
        print(f"\nREQUIREMENTS:")
        print(f"  Score:    {summary['score']:.1f} / {summary['pass_threshold']} minimum {'✅' if summary['score_passed'] else '❌'}")
        print(f"  Coverage: {summary['overall_coverage']:.1f}% / {summary['coverage_threshold']}% minimum {'✅' if summary['coverage_passed'] else '❌'}")
        
        if summary['passing']:
            print(f"\nSTATUS: ✅ PASSED (Score ≥ {summary['pass_threshold']} and Coverage ≥ {summary['coverage_threshold']}%)")
        else:
            failure_reasons = []
            if not summary['score_passed']:
                failure_reasons.append(f"need {summary['pass_threshold'] - summary['score']:.1f} more points")
            if not summary['coverage_passed']:
                failure_reasons.append(f"need {summary['coverage_threshold'] - summary['overall_coverage']:.1f}% more coverage")
            print(f"\nSTATUS: ❌ FAILED ({'; '.join(failure_reasons)})")
        print("=" * 60)

        if summary['feedback']:
            print("\n📋 FEEDBACK:")
            for feedback in summary['feedback']:
                print(f"  {feedback}")

        print()


def main():
    """Main entry point."""
    evaluator = TestEvaluator()
    summary = evaluator.save_results()
    evaluator.print_summary(summary)

    # Exit with appropriate code
    return 0 if summary['passing'] else 1


if __name__ == "__main__":
    sys.exit(main())

