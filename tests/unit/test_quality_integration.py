"""
Tests for Quality Assurance Module - Phase 2 Week 7

Tests for:
- Multi-level validation system
- Automated quality gates
- Compliance monitoring
- Quality metrics dashboard
- Automated testing framework
"""

import pytest
from pathlib import Path
from datetime import datetime
import json
import tempfile
import shutil

from agoy.quality.validation import (
    ValidationLevel,
    ValidationSeverity,
    ValidationResult,
    MultiLevelValidator,
    ValidationSystem,
)
from agoy.quality.gates import (
    GateStatus,
    QualityGateResult,
    QualityGate,
    ConstitutionPhaseGate,
    SpecificationPhaseGate,
    PlanningPhaseGate,
    ImplementationPhaseGate,
    ValidationPhaseGate,
    QualityGateSystem,
)
from agoy.quality.monitoring import (
    ComplianceLevel,
    ComplianceMetric,
    ComplianceReport,
    ComplianceMonitor,
)
from agoy.quality.metrics import (
    MetricType,
    QualityMetric,
    ProjectQualityScore,
    QualityMetrics,
    MetricsDashboard,
)
from agoy.quality.testing import (
    ExecutionStatus,
    FrameworkType,
    ExecutionResult,
    ExecutionReport,
    Executor,
)
from agoy.workflow.models import WorkflowPhase


@pytest.fixture
def temp_project_dir():
    """Create temporary project directory"""
    temp_dir = Path(tempfile.mkdtemp())
    yield temp_dir
    shutil.rmtree(temp_dir)


@pytest.fixture
def project_with_constitution(temp_project_dir):
    """Create project with constitution"""
    constitution_file = temp_project_dir / "agoy-constitution.md"
    constitution_file.write_text("""# Project Constitution

## Core Principles

### I. Spec-First Development
All features must be specified before implementation.

### II. Test-Driven Development
Tests must be written before implementation.

### III. Code Quality
Code must meet quality standards.

## Governance

Governance Model: Democratic

## Compliance

All code must be reviewed and tested.
""")
    return temp_project_dir


@pytest.fixture
def project_with_specs(project_with_constitution):
    """Create project with specifications"""
    specs_dir = project_with_constitution / "agoy-specs" / "feature-1"
    specs_dir.mkdir(parents=True, exist_ok=True)

    spec_file = specs_dir / "spec.json"
    spec_data = {
        "id": "feat-001",
        "title": "User Authentication",
        "description": "User authentication system",
        "requirements": [
            {"id": "req-001", "description": "User login", "priority": "must_have"}
        ],
        "acceptance_criteria": [
            {"given": "User credentials", "when": "User logs in", "then": "User is authenticated"}
        ],
    }
    spec_file.write_text(json.dumps(spec_data, indent=2))

    return project_with_constitution


class TestValidationResult:
    """Test ValidationResult model"""

    def test_create_validation_result(self):
        """Test creating validation result"""
        result = ValidationResult(
            level=ValidationLevel.FIELD,
            severity=ValidationSeverity.ERROR,
            message="Field is required",
            field_path="username",
            validator_name="required_validator",
        )

        assert result.level == ValidationLevel.FIELD
        assert result.severity == ValidationSeverity.ERROR
        assert result.is_error
        assert not result.is_warning

    def test_validation_result_to_dict(self):
        """Test converting validation result to dictionary"""
        result = ValidationResult(
            level=ValidationLevel.MODEL,
            severity=ValidationSeverity.WARNING,
            message="Model validation warning",
            validator_name="model_validator",
        )

        result_dict = result.to_dict()
        assert result_dict["level"] == "model"
        assert result_dict["severity"] == "warning"
        assert "timestamp" in result_dict


class TestMultiLevelValidator:
    """Test MultiLevelValidator"""

    def test_validate_field_required(self, temp_project_dir):
        """Test field validation - required"""
        validator = MultiLevelValidator(temp_project_dir)

        results = validator.validate_field("username", None, {"required": True})

        assert len(results) == 1
        assert results[0].is_error
        assert "required" in results[0].message.lower()

    def test_validate_field_type(self, temp_project_dir):
        """Test field validation - type"""
        validator = MultiLevelValidator(temp_project_dir)

        results = validator.validate_field("age", "not a number", {"type": int})

        assert len(results) == 1
        assert results[0].is_error
        assert "type" in results[0].message.lower()

    def test_validate_field_length(self, temp_project_dir):
        """Test field validation - min length"""
        validator = MultiLevelValidator(temp_project_dir)

        results = validator.validate_field("password", "123", {"min_length": 8})

        assert len(results) == 1
        assert results[0].is_error
        assert "8" in results[0].message

    def test_validate_system(self, project_with_constitution):
        """Test system-level validation"""
        validator = MultiLevelValidator(project_with_constitution)

        results = validator.validate_system()

        # Should have results (warnings are OK for missing optional components)
        assert isinstance(results, list)


class TestValidationSystem:
    """Test ValidationSystem"""

    def test_validate_all(self, project_with_constitution):
        """Test validating all levels"""
        system = ValidationSystem(project_with_constitution)

        results = system.validate_all()

        assert isinstance(results, dict)
        assert all(level in results for level in ["field", "model", "cross_model", "system", "constitutional"])

    def test_error_count(self, project_with_constitution):
        """Test counting errors"""
        system = ValidationSystem(project_with_constitution)
        results = system.validate_all()

        error_count = system.get_error_count(results)
        assert error_count >= 0

    def test_warning_count(self, project_with_constitution):
        """Test counting warnings"""
        system = ValidationSystem(project_with_constitution)
        results = system.validate_all()

        warning_count = system.get_warning_count(results)
        assert warning_count >= 0

    def test_generate_report(self, project_with_constitution):
        """Test generating validation report"""
        system = ValidationSystem(project_with_constitution)
        results = system.validate_all()

        report = system.generate_report(results)

        assert isinstance(report, str)
        assert "VALIDATION REPORT" in report


class TestQualityGateResult:
    """Test QualityGateResult model"""

    def test_create_gate_result(self):
        """Test creating quality gate result"""
        result = QualityGateResult(
            gate_name="Test Gate",
            phase=WorkflowPhase.CONSTITUTION,
            status=GateStatus.PASSED,
            message="All checks passed",
            checks_passed=5,
            checks_failed=0,
            checks_total=5,
        )

        assert result.is_passed
        assert result.success_rate == 100.0

    def test_gate_result_success_rate(self):
        """Test success rate calculation"""
        result = QualityGateResult(
            gate_name="Test Gate",
            phase=WorkflowPhase.SPECIFICATION,
            status=GateStatus.WARNING,
            message="Some checks failed",
            checks_passed=3,
            checks_failed=2,
            checks_total=5,
        )

        assert result.success_rate == 60.0
        assert not result.is_passed


class TestConstitutionPhaseGate:
    """Test ConstitutionPhaseGate"""

    def test_gate_passed(self, project_with_constitution):
        """Test gate passes with good constitution"""
        gate = ConstitutionPhaseGate(project_with_constitution)
        result = gate.check()

        # Should pass most checks
        assert result.checks_passed >= 3
        assert result.status in [GateStatus.PASSED, GateStatus.WARNING]

    def test_gate_failed_no_constitution(self, temp_project_dir):
        """Test gate fails without constitution"""
        gate = ConstitutionPhaseGate(temp_project_dir)
        result = gate.check()

        assert result.status == GateStatus.FAILED
        assert result.checks_failed > 0


class TestSpecificationPhaseGate:
    """Test SpecificationPhaseGate"""

    def test_gate_with_specs(self, project_with_specs):
        """Test gate with specifications"""
        gate = SpecificationPhaseGate(project_with_specs)
        result = gate.check()

        # Should pass some checks
        assert result.checks_passed >= 1
        assert isinstance(result.details, list)

    def test_gate_without_specs(self, project_with_constitution):
        """Test gate without specifications"""
        gate = SpecificationPhaseGate(project_with_constitution)
        result = gate.check()

        assert result.status in [GateStatus.FAILED, GateStatus.WARNING]


class TestQualityGateSystem:
    """Test QualityGateSystem"""

    def test_check_single_gate(self, project_with_constitution):
        """Test checking a single gate"""
        system = QualityGateSystem(project_with_constitution)
        result = system.check_gate(WorkflowPhase.CONSTITUTION)

        assert isinstance(result, QualityGateResult)
        assert result.phase == WorkflowPhase.CONSTITUTION

    def test_check_all_gates(self, project_with_specs):
        """Test checking all gates"""
        system = QualityGateSystem(project_with_specs)
        results = system.check_all_gates()

        assert len(results) >= 5
        assert WorkflowPhase.CONSTITUTION in results
        assert WorkflowPhase.SPECIFICATION in results

    def test_can_proceed(self, project_with_constitution):
        """Test can proceed check"""
        system = QualityGateSystem(project_with_constitution)
        can_proceed = system.can_proceed(WorkflowPhase.CONSTITUTION)

        assert isinstance(can_proceed, bool)

    def test_generate_report(self, project_with_constitution):
        """Test generating gates report"""
        system = QualityGateSystem(project_with_constitution)
        results = system.check_all_gates()
        report = system.generate_report(results)

        assert isinstance(report, str)
        assert "QUALITY GATES REPORT" in report


class TestComplianceMetric:
    """Test ComplianceMetric model"""

    def test_create_metric(self):
        """Test creating compliance metric"""
        metric = ComplianceMetric(
            name="Code Quality",
            category="quality",
            value=85.0,
            level=ComplianceLevel.GOOD,
        )

        assert metric.is_compliant
        assert metric.value == 85.0

    def test_metric_not_compliant(self):
        """Test non-compliant metric"""
        metric = ComplianceMetric(
            name="Test Coverage",
            category="quality",
            value=50.0,
            level=ComplianceLevel.POOR,
        )

        assert not metric.is_compliant


class TestComplianceMonitor:
    """Test ComplianceMonitor"""

    def test_calculate_compliance_level(self, temp_project_dir):
        """Test compliance level calculation"""
        monitor = ComplianceMonitor(temp_project_dir)

        assert monitor.calculate_compliance_level(98.0) == ComplianceLevel.EXCELLENT
        assert monitor.calculate_compliance_level(85.0) == ComplianceLevel.GOOD
        assert monitor.calculate_compliance_level(65.0) == ComplianceLevel.ACCEPTABLE
        assert monitor.calculate_compliance_level(45.0) == ComplianceLevel.POOR
        assert monitor.calculate_compliance_level(30.0) == ComplianceLevel.CRITICAL

    def test_monitor_constitutional_compliance(self, project_with_constitution):
        """Test constitutional compliance monitoring"""
        monitor = ComplianceMonitor(project_with_constitution)
        metric = monitor.monitor_constitutional_compliance()

        assert isinstance(metric, ComplianceMetric)
        assert metric.category == "governance"
        assert 0.0 <= metric.value <= 100.0

    def test_generate_compliance_report(self, project_with_constitution):
        """Test generating compliance report"""
        monitor = ComplianceMonitor(project_with_constitution, "Test Project")
        report = monitor.generate_compliance_report()

        assert isinstance(report, ComplianceReport)
        assert report.project_name == "Test Project"
        assert len(report.metrics) > 0
        assert 0.0 <= report.overall_score <= 100.0


class TestQualityMetric:
    """Test QualityMetric model"""

    def test_create_metric(self):
        """Test creating quality metric"""
        metric = QualityMetric(
            name="Test Coverage",
            type=MetricType.COVERAGE,
            value=85.0,
            target=80.0,
        )

        assert metric.meets_target
        assert metric.percentage_of_target >= 100.0

    def test_metric_below_target(self):
        """Test metric below target"""
        metric = QualityMetric(
            name="Code Quality",
            type=MetricType.QUALITY,
            value=70.0,
            target=90.0,
        )

        assert not metric.meets_target
        assert metric.percentage_of_target < 100.0


class TestQualityMetrics:
    """Test QualityMetrics calculator"""

    def test_calculate_validation_metrics(self, project_with_constitution):
        """Test validation metrics calculation"""
        calculator = QualityMetrics(project_with_constitution)
        metrics = calculator.calculate_validation_metrics()

        assert isinstance(metrics, list)
        for metric in metrics:
            assert isinstance(metric, QualityMetric)

    def test_calculate_coverage_metrics(self, project_with_specs):
        """Test coverage metrics calculation"""
        calculator = QualityMetrics(project_with_specs)
        metrics = calculator.calculate_coverage_metrics()

        assert isinstance(metrics, list)


class TestMetricsDashboard:
    """Test MetricsDashboard"""

    def test_calculate_project_score(self, project_with_constitution):
        """Test project score calculation"""
        dashboard = MetricsDashboard(project_with_constitution, "Test Project")
        score = dashboard.calculate_project_score()

        assert isinstance(score, ProjectQualityScore)
        assert 0.0 <= score.total_score <= 100.0
        assert score.grade in ["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D", "F"]

    def test_generate_dashboard(self, project_with_constitution):
        """Test dashboard generation"""
        dashboard = MetricsDashboard(project_with_constitution, "Test Project")
        output = dashboard.generate_dashboard()

        assert isinstance(output, str)
        assert "QUALITY METRICS DASHBOARD" in output
        assert "Test Project" in output

    def test_export_metrics(self, project_with_constitution):
        """Test metrics export"""
        dashboard = MetricsDashboard(project_with_constitution, "Test Project")
        exported = dashboard.export_metrics()

        assert isinstance(exported, dict)
        assert "project_name" in exported
        assert "overall_score" in exported
        assert "metrics" in exported


class TestExecutionResultModel:
    """Test ExecutionResult model"""

    def test_create_test_result(self):
        """Test creating test result"""
        result = ExecutionResult(
            test_name="test_example",
            status=ExecutionStatus.PASSED,
            duration=0.5,
        )

        assert result.is_passing
        assert not result.is_failing

    def test_failing_test_result(self):
        """Test failing test result"""
        result = ExecutionResult(
            test_name="test_failure",
            status=ExecutionStatus.FAILED,
            duration=0.3,
            error_message="Assertion failed",
        )

        assert not result.is_passing
        assert result.is_failing


class TestExecutionReportModel:
    """Test ExecutionReport model"""

    def test_create_test_report(self):
        """Test creating test report"""
        report = ExecutionReport(
            framework=FrameworkType.PYTEST,
            total_tests=10,
            passed=8,
            failed=2,
            skipped=0,
            errors=0,
            duration=5.0,
        )

        assert report.success_rate == 80.0
        assert not report.is_passing

    def test_passing_test_report(self):
        """Test passing test report"""
        report = ExecutionReport(
            framework=FrameworkType.PYTEST,
            total_tests=10,
            passed=10,
            failed=0,
            skipped=0,
            errors=0,
            duration=5.0,
        )

        assert report.success_rate == 100.0
        assert report.is_passing


class TestExecutorClass:
    """Test Executor class"""

    def test_create_runner(self, temp_project_dir):
        """Test creating test runner"""
        runner = Executor(temp_project_dir, FrameworkType.PYTEST)

        assert runner.project_path == temp_project_dir
        assert runner.framework == FrameworkType.PYTEST

    def test_parse_pytest_stdout(self, temp_project_dir):
        """Test parsing pytest stdout"""
        runner = Executor(temp_project_dir)

        stdout = """
        ======================== test session starts =========================
        collected 10 items

        test_example.py::test_one PASSED
        test_example.py::test_two PASSED

        ======================== 10 passed in 1.23s =========================
        """

        report = runner._parse_pytest_stdout(stdout, 1.23)

        assert report.framework == FrameworkType.PYTEST
        assert report.passed == 10
        assert report.duration == 1.23

    def test_generate_report_text(self, temp_project_dir):
        """Test generating report text"""
        runner = Executor(temp_project_dir)

        report = ExecutionReport(
            framework=FrameworkType.PYTEST,
            total_tests=10,
            passed=10,
            failed=0,
            skipped=0,
            errors=0,
            duration=5.0,
            summary="All tests passed",
        )

        text = runner.generate_report_text(report)

        assert isinstance(text, str)
        assert "TEST REPORT" in text
        assert "10" in text
        assert "PYTEST" in text.upper()


# Summary test
def test_quality_module_integration(project_with_specs):
    """Test integration of all quality components"""
    # Validation
    validation_system = ValidationSystem(project_with_specs)
    validation_results = validation_system.validate_all()
    assert isinstance(validation_results, dict)

    # Quality Gates
    gate_system = QualityGateSystem(project_with_specs)
    gate_results = gate_system.check_all_gates()
    assert len(gate_results) > 0

    # Compliance Monitoring
    monitor = ComplianceMonitor(project_with_specs, "Test Project")
    compliance_report = monitor.generate_compliance_report()
    assert isinstance(compliance_report, ComplianceReport)

    # Metrics Dashboard
    dashboard = MetricsDashboard(project_with_specs, "Test Project")
    score = dashboard.calculate_project_score()
    assert isinstance(score, ProjectQualityScore)

    print("\n✅ All Quality Assurance components working correctly!")
