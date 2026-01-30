#!/usr/bin/env python3
"""
Generate detailed HTML report for students showing their test results,
coverage metrics, and areas for improvement.
"""

import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, Any


class ReportGenerator:
    """Generates HTML reports for test evaluation results."""

    def __init__(
        self,
        summary_file: str = "test-results/summary.json",
        parsed_file: str = "test-results/parsed-data.json"
    ):
        self.summary_file = Path(summary_file)
        self.parsed_file = Path(parsed_file)
        self.summary = self._load_json(self.summary_file)
        self.parsed = self._load_json(self.parsed_file)

    def _load_json(self, file_path: Path) -> Dict[str, Any]:
        """Load JSON file."""
        if not file_path.exists():
            print(f"⚠️  Warning: {file_path} not found")
            return {}
        
        with open(file_path, "r") as f:
            return json.load(f)

    def generate_html(self) -> str:
        """Generate complete HTML report."""
        passing = self.summary.get("passing", False)
        score = self.summary.get("score", 0)
        max_score = self.summary.get("max_score", 100)
        threshold = self.summary.get("pass_threshold", 50)
        overall_coverage = self.summary.get("overall_coverage", 0)
        coverage_threshold = self.summary.get("coverage_threshold", 40)
        score_passed = self.summary.get("score_passed", False)
        coverage_passed = self.summary.get("coverage_passed", False)

        status_color = "#10b981" if passing else "#ef4444"
        status_text = "PASSED ✓" if passing else "FAILED ✗"
        progress_pct = (score / max_score) * 100
        coverage_pct = overall_coverage

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Test Evaluation Report - SQ DevOps Assignment</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            line-height: 1.6;
            color: #1f2937;
            background: #f9fafb;
            padding: 2rem;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 2rem;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 2rem;
            margin-bottom: 0.5rem;
        }}
        
        .header p {{
            opacity: 0.9;
        }}
        
        .status-banner {{
            background: {status_color};
            color: white;
            padding: 1.5rem;
            text-align: center;
            font-size: 1.5rem;
            font-weight: bold;
        }}
        
        .content {{
            padding: 2rem;
        }}
        
        .score-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 8px;
            padding: 2rem;
            margin-bottom: 2rem;
            text-align: center;
        }}
        
        .score-value {{
            font-size: 4rem;
            font-weight: bold;
            margin: 1rem 0;
        }}
        
        .progress-bar {{
            background: rgba(255, 255, 255, 0.2);
            border-radius: 999px;
            height: 20px;
            margin-top: 1rem;
            overflow: hidden;
        }}
        
        .progress-fill {{
            background: white;
            height: 100%;
            width: {progress_pct:.1f}%;
            border-radius: 999px;
            transition: width 1s ease;
        }}
        
        .section {{
            margin-bottom: 2rem;
        }}
        
        .section-title {{
            font-size: 1.5rem;
            font-weight: bold;
            margin-bottom: 1rem;
            color: #4f46e5;
            border-bottom: 2px solid #e5e7eb;
            padding-bottom: 0.5rem;
        }}
        
        .metric-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 1rem;
            margin-bottom: 1.5rem;
        }}
        
        .metric-card {{
            background: #f9fafb;
            border: 1px solid #e5e7eb;
            border-radius: 8px;
            padding: 1rem;
        }}
        
        .metric-card h3 {{
            font-size: 0.875rem;
            color: #6b7280;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-bottom: 0.5rem;
        }}
        
        .metric-value {{
            font-size: 1.5rem;
            font-weight: bold;
            color: #1f2937;
        }}
        
        .metric-score {{
            font-size: 0.875rem;
            color: #6b7280;
            margin-top: 0.25rem;
        }}
        
        .feedback-list {{
            background: #fef3c7;
            border-left: 4px solid #f59e0b;
            border-radius: 4px;
            padding: 1rem;
            margin-bottom: 1rem;
        }}
        
        .feedback-list h3 {{
            color: #92400e;
            margin-bottom: 0.5rem;
        }}
        
        .feedback-list ul {{
            list-style: none;
            padding-left: 0;
        }}
        
        .feedback-list li {{
            padding: 0.5rem 0;
            color: #78350f;
        }}
        
        .feedback-list li:before {{
            content: "→ ";
            font-weight: bold;
        }}
        
        .test-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 1rem;
            font-size: 0.875rem;
        }}
        
        .test-table th {{
            background: #f9fafb;
            padding: 0.75rem;
            text-align: left;
            font-weight: 600;
            border-bottom: 2px solid #e5e7eb;
        }}
        
        .test-table td {{
            padding: 0.75rem;
            border-bottom: 1px solid #e5e7eb;
        }}
        
        .test-table tr:hover {{
            background: #f9fafb;
        }}
        
        .badge {{
            display: inline-block;
            padding: 0.25rem 0.75rem;
            border-radius: 999px;
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
        }}
        
        .badge-success {{
            background: #d1fae5;
            color: #065f46;
        }}
        
        .badge-failure {{
            background: #fee2e2;
            color: #991b1b;
        }}
        
        .badge-skipped {{
            background: #e5e7eb;
            color: #374151;
        }}
        
        .footer {{
            background: #f9fafb;
            padding: 1.5rem;
            text-align: center;
            color: #6b7280;
            font-size: 0.875rem;
        }}
        
        @media print {{
            body {{
                padding: 0;
            }}
            .container {{
                box-shadow: none;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📊 Test Evaluation Report</h1>
            <p>SQ DevOps Assignment - Testing Practice</p>
        </div>
        
        <div class="status-banner">
            {status_text}
        </div>
        
        <div class="content">
            <div class="score-card">
                <div style="font-size: 1.2rem; margin-bottom: 1rem;">Passing Requirements</div>
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 2rem; text-align: center;">
                    <div>
                        <div style="font-size: 1rem; opacity: 0.9;">Score</div>
                        <div class="score-value" style="font-size: 3rem;">{score:.1f}/{max_score}</div>
                        <div>≥ {threshold} required {'✓' if score_passed else '✗'}</div>
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: {progress_pct:.1f}%;"></div>
                        </div>
                    </div>
                    <div>
                        <div style="font-size: 1rem; opacity: 0.9;">Coverage</div>
                        <div class="score-value" style="font-size: 3rem;">{overall_coverage:.1f}%</div>
                        <div>≥ {coverage_threshold}% required {'✓' if coverage_passed else '✗'}</div>
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: {coverage_pct:.1f}%;"></div>
                        </div>
                    </div>
                </div>
                <div style="margin-top: 1.5rem; font-size: 0.9rem; opacity: 0.95;">
                    You must meet BOTH requirements to pass
                </div>
            </div>
"""

        # Add feedback section
        if self.summary.get("feedback"):
            html += self._generate_feedback_section()

        # Add backend section
        html += self._generate_backend_section()

        # Add frontend section
        html += self._generate_frontend_section()

        # Add quality section
        html += self._generate_quality_section()

        # Add recommendations
        html += self._generate_recommendations()

        # Close HTML
        html += f"""
        </div>
        
        <div class="footer">
            <p>Generated on {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC</p>
            <p>GitLab CI/CD Pipeline - SQ DevOps Assignment</p>
        </div>
    </div>
</body>
</html>
"""

        return html

    def _generate_feedback_section(self) -> str:
        """Generate feedback section."""
        feedback_items = self.summary.get("feedback", [])
        if not feedback_items:
            return ""

        items_html = "".join([f"<li>{item}</li>" for item in feedback_items])

        return f"""
            <div class="section">
                <div class="feedback-list">
                    <h3>📋 Areas for Improvement</h3>
                    <ul>
                        {items_html}
                    </ul>
                </div>
            </div>
"""

    def _generate_backend_section(self) -> str:
        """Generate backend test results section."""
        backend = self.summary["breakdown"]["backend"]
        
        # Get test counts with fallback for backward compatibility
        unit_passing = backend['unit_tests'].get('passing', backend['unit_tests']['count'] - backend['unit_tests']['failures'])
        unit_count = backend['unit_tests']['count']
        integration_passing = backend['integration_tests'].get('passing', backend['integration_tests']['count'] - backend['integration_tests']['failures'])
        integration_count = backend['integration_tests']['count']
        
        return f"""
            <div class="section">
                <h2 class="section-title">📦 Backend Tests ({backend['total_score']:.1f}/{backend['max_score']} points)</h2>
                
                <div class="metric-grid">
                    <div class="metric-card">
                        <h3>Unit Tests</h3>
                        <div class="metric-value">{unit_passing}/{unit_count} passing</div>
                        <div class="metric-score">Score: {backend['unit_tests']['score']:.1f}/{backend['unit_tests']['max_score']} pts</div>
                        <div class="metric-score">Failures: {backend['unit_tests']['failures']}, Skipped: {backend['unit_tests'].get('skipped', 0)}</div>
                    </div>
                    
                    <div class="metric-card">
                        <h3>Integration Tests</h3>
                        <div class="metric-value">{integration_passing}/{integration_count} passing</div>
                        <div class="metric-score">Score: {backend['integration_tests']['score']:.1f}/{backend['integration_tests']['max_score']} pts</div>
                        <div class="metric-score">Failures: {backend['integration_tests']['failures']}, Skipped: {backend['integration_tests'].get('skipped', 0)}</div>
                    </div>
                    
                    <div class="metric-card">
                        <h3>Line Coverage</h3>
                        <div class="metric-value">{backend['coverage']['line']:.1f}%</div>
                        <div class="metric-score">Target: 70%</div>
                    </div>
                    
                    <div class="metric-card">
                        <h3>Branch Coverage</h3>
                        <div class="metric-value">{backend['coverage']['branch']:.1f}%</div>
                        <div class="metric-score">Target: 60%</div>
                    </div>
                </div>
                
                {self._generate_test_list("Backend Unit Tests", self.parsed['backend']['unit_tests']['tests'])}
                {self._generate_test_list("Backend Integration Tests", self.parsed['backend']['integration_tests']['tests'])}
            </div>
"""

    def _generate_frontend_section(self) -> str:
        """Generate frontend test results section."""
        frontend = self.summary["breakdown"]["frontend"]
        
        # Get test counts with fallback for backward compatibility
        unit_passing = frontend['unit_tests'].get('passing', frontend['unit_tests']['count'] - frontend['unit_tests']['failures'])
        unit_count = frontend['unit_tests']['count']
        integration_passing = frontend['integration_tests'].get('passing', frontend['integration_tests']['count'] - frontend['integration_tests']['failures'])
        integration_count = frontend['integration_tests']['count']
        e2e_passing = frontend['e2e_tests'].get('passing', frontend['e2e_tests']['count'] - frontend['e2e_tests']['failures'])
        e2e_count = frontend['e2e_tests']['count']
        
        return f"""
            <div class="section">
                <h2 class="section-title">🎨 Frontend Tests ({frontend['total_score']:.1f}/{frontend['max_score']} points)</h2>
                
                <div class="metric-grid">
                    <div class="metric-card">
                        <h3>Unit Tests</h3>
                        <div class="metric-value">{unit_passing}/{unit_count} passing</div>
                        <div class="metric-score">Score: {frontend['unit_tests']['score']:.1f}/{frontend['unit_tests']['max_score']} pts</div>
                        <div class="metric-score">Failures: {frontend['unit_tests']['failures']}, Skipped: {frontend['unit_tests'].get('skipped', 0)}</div>
                    </div>
                    
                    <div class="metric-card">
                        <h3>Integration Tests</h3>
                        <div class="metric-value">{integration_passing}/{integration_count} passing</div>
                        <div class="metric-score">Score: {frontend['integration_tests']['score']:.1f}/{frontend['integration_tests']['max_score']} pts</div>
                        <div class="metric-score">Failures: {frontend['integration_tests']['failures']}, Skipped: {frontend['integration_tests'].get('skipped', 0)}</div>
                    </div>
                    
                    <div class="metric-card">
                        <h3>E2E Tests</h3>
                        <div class="metric-value">{e2e_passing}/{e2e_count} passing</div>
                        <div class="metric-score">Score: {frontend['e2e_tests']['score']:.1f}/{frontend['e2e_tests']['max_score']} pts</div>
                        <div class="metric-score">Failures: {frontend['e2e_tests']['failures']}, Skipped: {frontend['e2e_tests'].get('skipped', 0)}</div>
                    </div>
                    
                    <div class="metric-card">
                        <h3>Line Coverage</h3>
                        <div class="metric-value">{frontend['coverage']['line']:.1f}%</div>
                        <div class="metric-score">Target: 70%</div>
                    </div>
                </div>
                
                {self._generate_test_list("Frontend Unit Tests", self.parsed['frontend']['unit_tests']['tests'])}
                {self._generate_test_list("Frontend Integration Tests", self.parsed['frontend']['integration_tests']['tests'])}
                {self._generate_test_list("E2E Tests", self.parsed['frontend']['e2e_tests']['tests'])}
            </div>
"""

    def _generate_quality_section(self) -> str:
        """Generate quality metrics section."""
        quality = self.summary["breakdown"]["quality"]
        
        # Build metric cards dynamically based on available data
        metric_cards = []
        
        # All tests passing metric
        if "all_tests_passing" in quality:
            metric_cards.append(f"""
                    <div class="metric-card">
                        <h3>All Tests Passing</h3>
                        <div class="metric-value">{quality['all_tests_passing']['failures']} failures</div>
                        <div class="metric-score">Score: {quality['all_tests_passing']['score']:.1f}/{quality['all_tests_passing']['max_score']} pts</div>
                    </div>
            """)
        
        # No skipped tests metric (optional)
        if "no_skipped_tests" in quality:
            metric_cards.append(f"""
                    <div class="metric-card">
                        <h3>No Skipped Tests</h3>
                        <div class="metric-value">{quality['no_skipped_tests']['skipped']} skipped</div>
                        <div class="metric-score">Score: {quality['no_skipped_tests']['score']:.1f}/{quality['no_skipped_tests']['max_score']} pts</div>
                    </div>
            """)
        
        # Test structure metric (optional)
        if "test_structure" in quality:
            metric_cards.append(f"""
                    <div class="metric-card">
                        <h3>Test Structure</h3>
                        <div class="metric-value">{quality['test_structure']['total_tests']} total</div>
                        <div class="metric-score">Score: {quality['test_structure']['score']:.1f}/{quality['test_structure']['max_score']} pts</div>
                    </div>
            """)
        
        metrics_html = "".join(metric_cards)
        
        return f"""
            <div class="section">
                <h2 class="section-title">✨ Test Quality ({quality['total_score']:.1f}/{quality['max_score']} points)</h2>
                
                <div class="metric-grid">
{metrics_html}
                </div>
            </div>
"""

    def _generate_test_list(self, title: str, tests: list) -> str:
        """Generate a table of tests."""
        if not tests or len(tests) == 0:
            return ""

        rows = []
        for test in tests[:20]:  # Limit to first 20 tests
            status = test.get("status", "unknown")
            badge_class = {
                "passed": "badge-success",
                "failed": "badge-failure",
                "skipped": "badge-skipped"
            }.get(status, "badge-skipped")

            name = test.get("name", "Unknown")
            classname = test.get("classname", "")
            time = test.get("time", 0)

            rows.append(f"""
                <tr>
                    <td>{name}</td>
                    <td>{classname}</td>
                    <td><span class="badge {badge_class}">{status}</span></td>
                    <td>{time:.3f}s</td>
                </tr>
            """)

        rows_html = "".join(rows)

        more_info = ""
        if len(tests) > 20:
            more_info = f"<p style='margin-top: 0.5rem; color: #6b7280; font-size: 0.875rem;'>Showing first 20 of {len(tests)} tests</p>"

        return f"""
            <div style="margin-top: 1.5rem;">
                <h3 style="font-size: 1.125rem; margin-bottom: 0.5rem;">{title}</h3>
                <table class="test-table">
                    <thead>
                        <tr>
                            <th>Test Name</th>
                            <th>Class</th>
                            <th>Status</th>
                            <th>Time</th>
                        </tr>
                    </thead>
                    <tbody>
                        {rows_html}
                    </tbody>
                </table>
                {more_info}
            </div>
"""

    def _generate_recommendations(self) -> str:
        """Generate recommendations for improvement."""
        score = self.summary.get("score", 0)
        passing = self.summary.get("passing", False)
        overall_coverage = self.summary.get("overall_coverage", 0)
        coverage_threshold = self.summary.get("coverage_threshold", 40)
        score_passed = self.summary.get("score_passed", False)
        coverage_passed = self.summary.get("coverage_passed", False)

        if passing:
            return """
            <div class="section">
                <h2 class="section-title">🎉 Congratulations!</h2>
                <p>You have successfully completed the assignment! Your tests meet both requirements for passing:</p>
                <ul style="margin-left: 1.5rem; margin-top: 0.5rem;">
                    <li>✓ Score of 50+ points</li>
                    <li>✓ Overall coverage of 40%+</li>
                </ul>
                <p>Consider improving your score further by:</p>
                <ul style="margin-left: 1.5rem;">
                    <li>Adding more edge case tests</li>
                    <li>Increasing code coverage to 70%+</li>
                    <li>Testing error scenarios thoroughly</li>
                    <li>Adding more integration and E2E tests</li>
                </ul>
            </div>
"""

        recommendations = []
        backend = self.summary["breakdown"]["backend"]
        frontend = self.summary["breakdown"]["frontend"]

        # Prioritize coverage if it's failing
        if not coverage_passed:
            recommendations.append(f"<strong>Critical: Increase overall coverage from {overall_coverage:.1f}% to at least {coverage_threshold}%</strong>")
        
        if backend["unit_tests"]["count"] < 8:
            recommendations.append("Add more backend unit tests for Task model and TaskService")
        if backend["integration_tests"]["count"] < 5:
            recommendations.append("Add more backend integration tests for Repository and Controller")
        if backend["coverage"]["line"] < 70:
            recommendations.append("Increase backend test coverage by testing more code paths")
        
        if frontend["unit_tests"]["count"] < 8:
            recommendations.append("Add more frontend unit tests for components and services")
        if frontend["integration_tests"]["count"] < 3:
            recommendations.append("Add more frontend integration tests for App component")
        if frontend["e2e_tests"]["count"] < 5:
            recommendations.append("Add more E2E tests for user workflows")
        if frontend["coverage"]["line"] < 70:
            recommendations.append("Increase frontend test coverage")

        recs_html = "".join([f"<li>{rec}</li>" for rec in recommendations])

        # Build status message
        status_msg = "To pass the assignment, you need BOTH:"
        status_items = [
            f"<li>Score: {score:.1f}/100 (≥50 required) {'✓' if score_passed else '✗ - need ' + str(50 - score) + ' more points'}</li>",
            f"<li>Coverage: {overall_coverage:.1f}% (≥{coverage_threshold}% required) {'✓' if coverage_passed else '✗ - need ' + str(coverage_threshold - overall_coverage) + '% more coverage'}</li>"
        ]

        return f"""
            <div class="section">
                <h2 class="section-title">💡 Next Steps</h2>
                <p><strong>{status_msg}</strong></p>
                <ul style="margin-left: 1.5rem; margin-top: 0.5rem; margin-bottom: 1rem;">
                    {"".join(status_items)}
                </ul>
                <p>Focus on:</p>
                <ul style="margin-left: 1.5rem; margin-top: 0.5rem;">
                    {recs_html}
                </ul>
                <p style="margin-top: 1rem;">Review the README.md for detailed test requirements and examples.</p>
            </div>
"""

    def save_report(self, output_file: str = "test-results/detailed-report.html") -> None:
        """Generate and save HTML report."""
        html = self.generate_html()
        
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, "w") as f:
            f.write(html)

        print(f"✅ Detailed report saved to {output_file}")


def main():
    """Main entry point."""
    print("📝 Generating detailed HTML report...\n")
    
    generator = ReportGenerator()
    generator.save_report()

    return 0


if __name__ == "__main__":
    sys.exit(main())

