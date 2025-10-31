"""
Automated Testing Framework

Provides comprehensive testing capabilities:
- Test runner and executor
- Test report generation
- Test result analysis
- Framework integration (pytest)
"""

from enum import Enum
from typing import List, Dict, Any, Optional
from pathlib import Path
from datetime import datetime
import subprocess
import json

from pydantic import BaseModel, Field, ConfigDict


class ExecutionStatus(str, Enum):
    """Test execution status enumeration"""

    PASSED = "passed"
    FAILED = "failed"
    SKIPPED = "skipped"
    ERROR = "error"
    XFAILED = "xfailed"  # Expected failure
    XPASSED = "xpassed"  # Unexpected pass


class FrameworkType(str, Enum):
    """Supported test frameworks"""

    PYTEST = "pytest"
    UNITTEST = "unittest"
    NOSE = "nose"
    CUSTOM = "custom"


class ExecutionResult(BaseModel):
    """Single test execution result"""

    model_config = ConfigDict(use_enum_values=True)

    test_name: str
    status: ExecutionStatus
    duration: float  # seconds
    error_message: Optional[str] = None
    error_traceback: Optional[str] = None
    test_file: Optional[str] = None
    test_function: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)
    metadata: Dict[str, Any] = Field(default_factory=dict)

    @property
    def is_passing(self) -> bool:
        """Check if test passed"""
        return self.status == ExecutionStatus.PASSED

    @property
    def is_failing(self) -> bool:
        """Check if test failed"""
        return self.status in [ExecutionStatus.FAILED, ExecutionStatus.ERROR]

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "test_name": self.test_name,
            "status": self.status,
            "duration": self.duration,
            "error_message": self.error_message,
            "error_traceback": self.error_traceback,
            "test_file": self.test_file,
            "test_function": self.test_function,
            "timestamp": self.timestamp.isoformat(),
            "metadata": self.metadata,
        }


class ExecutionReport(BaseModel):
    """Comprehensive test execution report"""

    model_config = ConfigDict(use_enum_values=True)

    framework: FrameworkType
    total_tests: int
    passed: int
    failed: int
    skipped: int
    errors: int
    duration: float  # seconds
    coverage: Optional[float] = None  # percentage
    timestamp: datetime = Field(default_factory=datetime.now)
    results: List[ExecutionResult] = Field(default_factory=list)
    summary: str = ""

    @property
    def success_rate(self) -> float:
        """Calculate success rate"""
        if self.total_tests == 0:
            return 0.0
        return (self.passed / self.total_tests) * 100

    @property
    def is_passing(self) -> bool:
        """Check if all tests passed"""
        return self.failed == 0 and self.errors == 0

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "framework": self.framework,
            "total_tests": self.total_tests,
            "passed": self.passed,
            "failed": self.failed,
            "skipped": self.skipped,
            "errors": self.errors,
            "duration": self.duration,
            "coverage": self.coverage,
            "success_rate": self.success_rate,
            "is_passing": self.is_passing,
            "timestamp": self.timestamp.isoformat(),
            "results": [r.to_dict() for r in self.results],
            "summary": self.summary,
        }


class Executor:
    """Automated test executor"""

    def __init__(self, project_path: Path, framework: FrameworkType = FrameworkType.PYTEST):
        """
        Initialize test executor

        Args:
            project_path: Path to project root
            framework: Test framework to use
        """
        self.project_path = project_path
        self.framework = framework

    def run_tests(
        self, test_path: Optional[str] = None, options: Optional[List[str]] = None
    ) -> ExecutionReport:
        """
        Run tests and generate report

        Args:
            test_path: Specific test file or directory (default: tests/)
            options: Additional framework options

        Returns:
            Test report
        """
        if self.framework == FrameworkType.PYTEST:
            return self._run_pytest(test_path, options)
        elif self.framework == FrameworkType.UNITTEST:
            return self._run_unittest(test_path, options)
        else:
            raise ValueError(f"Unsupported test framework: {self.framework}")

    def _run_pytest(
        self, test_path: Optional[str] = None, options: Optional[List[str]] = None
    ) -> ExecutionReport:
        """
        Run pytest tests

        Args:
            test_path: Path to tests
            options: Pytest options

        Returns:
            Test report
        """
        test_target = test_path or "tests"
        cmd = ["python3", "-m", "pytest", test_target, "--json-report", "--json-report-file=.test-report.json"]

        if options:
            cmd.extend(options)

        start_time = datetime.now()
        result = subprocess.run(
            cmd, cwd=self.project_path, capture_output=True, text=True, timeout=300
        )
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        # Parse pytest output
        report_file = self.project_path / ".test-report.json"
        if report_file.exists():
            try:
                with open(report_file) as f:
                    pytest_data = json.load(f)

                test_results = []
                for test in pytest_data.get("tests", []):
                    test_results.append(
                        ExecutionResult(
                            test_name=test.get("nodeid", "unknown"),
                            status=self._map_pytest_status(test.get("outcome", "failed")),
                            duration=test.get("duration", 0.0),
                            error_message=test.get("call", {}).get("longrepr"),
                            test_file=test.get("file"),
                            test_function=test.get("name"),
                        )
                    )

                summary = pytest_data.get("summary", {})
                return ExecutionReport(
                    framework=FrameworkType.PYTEST,
                    total_tests=summary.get("total", 0),
                    passed=summary.get("passed", 0),
                    failed=summary.get("failed", 0),
                    skipped=summary.get("skipped", 0),
                    errors=summary.get("error", 0),
                    duration=pytest_data.get("duration", duration),
                    results=test_results,
                    summary=f"Pytest run completed: {summary.get('passed', 0)} passed, {summary.get('failed', 0)} failed",
                )
            except Exception as e:
                # Fallback to parsing stdout
                return self._parse_pytest_stdout(result.stdout, duration)
        else:
            # Fallback to parsing stdout
            return self._parse_pytest_stdout(result.stdout, duration)

    def _parse_pytest_stdout(self, stdout: str, duration: float) -> ExecutionReport:
        """Parse pytest stdout output"""
        lines = stdout.split("\n")

        passed = 0
        failed = 0
        skipped = 0
        errors = 0

        for line in lines:
            if " passed" in line:
                # Extract numbers from summary line
                parts = line.split()
                for i, part in enumerate(parts):
                    if part == "passed":
                        try:
                            passed = int(parts[i - 1])
                        except (ValueError, IndexError):
                            pass
                    elif part == "failed":
                        try:
                            failed = int(parts[i - 1])
                        except (ValueError, IndexError):
                            pass
                    elif part == "skipped":
                        try:
                            skipped = int(parts[i - 1])
                        except (ValueError, IndexError):
                            pass
                    elif part == "error":
                        try:
                            errors = int(parts[i - 1])
                        except (ValueError, IndexError):
                            pass

        total = passed + failed + skipped + errors

        return ExecutionReport(
            framework=FrameworkType.PYTEST,
            total_tests=total,
            passed=passed,
            failed=failed,
            skipped=skipped,
            errors=errors,
            duration=duration,
            summary=f"Pytest run completed: {passed} passed, {failed} failed, {skipped} skipped",
        )

    def _map_pytest_status(self, outcome: str) -> ExecutionStatus:
        """Map pytest outcome to ExecutionStatus"""
        mapping = {
            "passed": ExecutionStatus.PASSED,
            "failed": ExecutionStatus.FAILED,
            "skipped": ExecutionStatus.SKIPPED,
            "error": ExecutionStatus.ERROR,
            "xfailed": ExecutionStatus.XFAILED,
            "xpassed": ExecutionStatus.XPASSED,
        }
        return mapping.get(outcome, ExecutionStatus.ERROR)

    def _run_unittest(
        self, test_path: Optional[str] = None, options: Optional[List[str]] = None
    ) -> ExecutionReport:
        """
        Run unittest tests

        Args:
            test_path: Path to tests
            options: Unittest options

        Returns:
            Test report
        """
        test_target = test_path or "tests"
        cmd = ["python3", "-m", "unittest", "discover", "-s", test_target]

        if options:
            cmd.extend(options)

        start_time = datetime.now()
        result = subprocess.run(
            cmd, cwd=self.project_path, capture_output=True, text=True, timeout=300
        )
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        # Parse unittest output
        stdout = result.stdout + result.stderr
        lines = stdout.split("\n")

        passed = 0
        failed = 0
        errors = 0

        for line in lines:
            if line.startswith("OK"):
                # Extract test count
                parts = line.split()
                if len(parts) >= 2:
                    try:
                        passed = int(parts[1])
                    except ValueError:
                        pass
            elif line.startswith("FAILED"):
                # Parse failure summary
                parts = line.split()
                for i, part in enumerate(parts):
                    if part.startswith("failures="):
                        try:
                            failed = int(part.split("=")[1])
                        except ValueError:
                            pass
                    elif part.startswith("errors="):
                        try:
                            errors = int(part.split("=")[1])
                        except ValueError:
                            pass

        total = passed + failed + errors

        return ExecutionReport(
            framework=FrameworkType.UNITTEST,
            total_tests=total,
            passed=passed,
            failed=failed,
            skipped=0,
            errors=errors,
            duration=duration,
            summary=f"Unittest run completed: {passed} passed, {failed} failed",
        )

    def run_with_coverage(
        self, test_path: Optional[str] = None, min_coverage: float = 80.0
    ) -> ExecutionReport:
        """
        Run tests with coverage analysis

        Args:
            test_path: Path to tests
            min_coverage: Minimum required coverage percentage

        Returns:
            Test report with coverage data
        """
        if self.framework != FrameworkType.PYTEST:
            raise ValueError("Coverage analysis only supported with pytest")

        test_target = test_path or "tests"
        cmd = [
            "python3",
            "-m",
            "pytest",
            test_target,
            "--cov=src",
            f"--cov-fail-under={min_coverage}",
            "--cov-report=json",
            "--json-report",
            "--json-report-file=.test-report.json",
        ]

        start_time = datetime.now()
        result = subprocess.run(
            cmd, cwd=self.project_path, capture_output=True, text=True, timeout=300
        )
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        # Get test report
        report = self._run_pytest(test_path)

        # Add coverage data
        coverage_file = self.project_path / "coverage.json"
        if coverage_file.exists():
            try:
                with open(coverage_file) as f:
                    coverage_data = json.load(f)
                    report.coverage = coverage_data.get("totals", {}).get("percent_covered")
            except Exception:
                pass

        return report

    def generate_report_text(self, report: ExecutionReport) -> str:
        """
        Generate formatted test report

        Args:
            report: Test report

        Returns:
            Formatted report string
        """
        lines = []
        lines.append("=" * 70)
        lines.append("TEST REPORT")
        lines.append("=" * 70)
        lines.append("")

        # Summary
        lines.append(f"Framework: {report.framework.upper()}")
        lines.append(f"Duration: {report.duration:.2f} seconds")
        lines.append("")

        # Results
        status_symbol = "✅" if report.is_passing else "❌"
        lines.append(f"{status_symbol} Test Results:")
        lines.append(f"   Total Tests: {report.total_tests}")
        lines.append(f"   Passed:      {report.passed} ({report.success_rate:.1f}%)")
        lines.append(f"   Failed:      {report.failed}")
        lines.append(f"   Skipped:     {report.skipped}")
        lines.append(f"   Errors:      {report.errors}")

        if report.coverage is not None:
            lines.append(f"   Coverage:    {report.coverage:.1f}%")

        lines.append("")

        # Failed tests details
        if report.results:
            failed_tests = [r for r in report.results if r.is_failing]
            if failed_tests:
                lines.append("❌ FAILED TESTS:")
                lines.append("-" * 70)
                for test in failed_tests:
                    lines.append(f"   {test.test_name}")
                    if test.error_message:
                        lines.append(f"   Error: {test.error_message[:200]}")
                    lines.append("")

        lines.append("=" * 70)
        lines.append(f"Generated: {report.timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append("=" * 70)

        return "\n".join(lines)

    def save_report(self, report: ExecutionReport, output_file: Optional[Path] = None) -> None:
        """
        Save test report to file

        Args:
            report: Test report
            output_file: Output file path (default: .agoy/test-report.json)
        """
        if output_file is None:
            output_file = self.project_path / ".agoy" / "test-report.json"

        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_text(json.dumps(report.to_dict(), indent=2))
