#!/bin/bash
# AGOY Agent Installation Verification Script
# Tests installation across different Python versions and environments

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

# Color codes
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Test results
TOTAL_TESTS=0
PASSED_TESTS=0
FAILED_TESTS=0

# Log functions
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[✓]${NC} $1"
    PASSED_TESTS=$((PASSED_TESTS + 1))
}

log_error() {
    echo -e "${RED}[✗]${NC} $1"
    FAILED_TESTS=$((FAILED_TESTS + 1))
}

log_warning() {
    echo -e "${YELLOW}[!]${NC} $1"
}

# Test functions
run_test() {
    TOTAL_TESTS=$((TOTAL_TESTS + 1))
    local test_name="$1"
    log_info "Running: $test_name"
}

# 1. Test Python version detection
test_python_version() {
    run_test "Python version detection"
    
    local python_cmd="$1"
    local version=$($python_cmd --version 2>&1 | awk '{print $2}')
    local major=$(echo $version | cut -d. -f1)
    local minor=$(echo $version | cut -d. -f2)
    
    if [ "$major" -eq 3 ] && [ "$minor" -ge 9 ]; then
        log_success "Python $version detected (>= 3.9 required)"
        return 0
    else
        log_error "Python $version detected (< 3.9, not supported)"
        return 1
    fi
}

# 2. Test virtual environment creation
test_venv_creation() {
    run_test "Virtual environment creation"
    
    local python_cmd="$1"
    local venv_path="$2"
    
    if $python_cmd -m venv "$venv_path"; then
        log_success "Virtual environment created at $venv_path"
        return 0
    else
        log_error "Failed to create virtual environment"
        return 1
    fi
}

# 3. Test package installation
test_package_installation() {
    run_test "Package installation"
    
    local venv_path="$1"
    local install_method="$2"
    
    source "$venv_path/bin/activate"
    
    # Upgrade pip and install setuptools
    log_info "Upgrading pip and installing setuptools..."
    pip install --upgrade pip setuptools wheel > /dev/null 2>&1
    
    case "$install_method" in
        "editable")
            if pip install -e "$PROJECT_ROOT"; then
                log_success "Editable installation succeeded"
                deactivate
                return 0
            else
                log_error "Editable installation failed"
                deactivate
                return 1
            fi
            ;;
        "wheel")
            local wheel_file=$(find "$PROJECT_ROOT/dist" -name "*.whl" | head -n 1)
            if [ -z "$wheel_file" ]; then
                log_error "No wheel file found in dist/"
                deactivate
                return 1
            fi
            if pip install "$wheel_file"; then
                log_success "Wheel installation succeeded"
                deactivate
                return 0
            else
                log_error "Wheel installation failed"
                deactivate
                return 1
            fi
            ;;
        "sdist")
            local sdist_file=$(find "$PROJECT_ROOT/dist" -name "*.tar.gz" | head -n 1)
            if [ -z "$sdist_file" ]; then
                log_error "No sdist file found in dist/"
                deactivate
                return 1
            fi
            if pip install "$sdist_file"; then
                log_success "Sdist installation succeeded"
                deactivate
                return 0
            else
                log_error "Sdist installation failed"
                deactivate
                return 1
            fi
            ;;
        *)
            log_error "Unknown installation method: $install_method"
            deactivate
            return 1
            ;;
    esac
}

# 4. Test CLI availability
test_cli_availability() {
    run_test "CLI availability"
    
    local venv_path="$1"
    
    source "$venv_path/bin/activate"
    
    if command -v agoy &> /dev/null; then
        log_success "agoy command available"
        deactivate
        return 0
    else
        log_error "agoy command not found"
        deactivate
        return 1
    fi
}

# 5. Test version command
test_version_command() {
    run_test "Version command"
    
    local venv_path="$1"
    
    source "$venv_path/bin/activate"
    
    local version_output=$(agoy --version 2>&1)
    if echo "$version_output" | grep -q "3.0.0-rc1"; then
        log_success "Version command works: $version_output"
        deactivate
        return 0
    else
        log_error "Version command failed or wrong version: $version_output"
        deactivate
        return 1
    fi
}

# 6. Test help command
test_help_command() {
    run_test "Help command"
    
    local venv_path="$1"
    
    source "$venv_path/bin/activate"
    
    if agoy --help &> /dev/null; then
        log_success "Help command works"
        deactivate
        return 0
    else
        log_error "Help command failed"
        deactivate
        return 1
    fi
}

# 7. Test module imports
test_module_imports() {
    run_test "Module imports"
    
    local venv_path="$1"
    
    source "$venv_path/bin/activate"
    
    local import_test=$(cat <<EOF
import sys
try:
    from agoy.cli import main
    from agoy.generator import AgoyGenerator
    from agoy.constitution.engine import ConstitutionalEngine
    from agoy.changes.manager import ChangeManager
    from agoy.workflow.engine import WorkflowEngine
    from agoy.templates.engine import TemplateEngine
    from agoy.quality.validation import ValidationSystem
    from agoy.analytics.engine import AnalyticsEngine
    print("SUCCESS")
except Exception as e:
    print(f"FAILED: {e}")
    sys.exit(1)
EOF
)
    
    local result=$(python -c "$import_test")
    if [ "$result" = "SUCCESS" ]; then
        log_success "All core modules import successfully"
        deactivate
        return 0
    else
        log_error "Module import failed: $result"
        deactivate
        return 1
    fi
}

# 8. Test dependencies
test_dependencies() {
    run_test "Dependencies check"
    
    local venv_path="$1"
    
    source "$venv_path/bin/activate"
    
    local deps=("rich" "jinja2" "pyyaml" "toml")
    local all_deps_ok=true
    
    for dep in "${deps[@]}"; do
        if python -c "import ${dep}" 2>/dev/null; then
            log_info "  ✓ $dep installed"
        else
            log_error "  ✗ $dep missing"
            all_deps_ok=false
        fi
    done
    
    deactivate
    
    if $all_deps_ok; then
        log_success "All dependencies installed"
        return 0
    else
        log_error "Some dependencies missing"
        return 1
    fi
}

# 9. Test project initialization
test_project_init() {
    run_test "Project initialization"
    
    local venv_path="$1"
    local test_project_dir="$2/test_init_project"
    
    source "$venv_path/bin/activate"
    
    mkdir -p "$test_project_dir"
    cd "$test_project_dir"
    
    if agoy project init test_project --skip-interactive 2>/dev/null; then
        log_success "Project initialization succeeded"
        cd - > /dev/null
        deactivate
        return 0
    else
        log_error "Project initialization failed"
        cd - > /dev/null
        deactivate
        return 1
    fi
}

# 10. Test AGENTS.md generation
test_agents_generation() {
    run_test "AGENTS.md generation"
    
    local venv_path="$1"
    local test_project_dir="$2/test_agents_project"
    
    source "$venv_path/bin/activate"
    
    mkdir -p "$test_project_dir"
    cd "$test_project_dir"
    
    if agoy generate --output-dir . --ui-lang en 2>/dev/null; then
        if [ -f "AGENTS.md" ]; then
            log_success "AGENTS.md generated successfully"
            cd - > /dev/null
            deactivate
            return 0
        else
            log_error "AGENTS.md not found after generation"
            cd - > /dev/null
            deactivate
            return 1
        fi
    else
        log_error "AGENTS.md generation failed"
        cd - > /dev/null
        deactivate
        return 1
    fi
}

# Main test suite
run_test_suite() {
    local python_cmd="$1"
    local python_version=$($python_cmd --version 2>&1 | awk '{print $2}')
    local test_dir="/tmp/agoy_install_test_$(date +%s)"
    
    echo ""
    echo "=================================================="
    echo "  Testing Python $python_version"
    echo "=================================================="
    echo ""
    
    # Create test directory
    mkdir -p "$test_dir"
    
    # Run tests
    test_python_version "$python_cmd" || return 1
    
    # Test editable installation
    local venv_editable="$test_dir/venv_editable"
    test_venv_creation "$python_cmd" "$venv_editable" || return 1
    test_package_installation "$venv_editable" "editable" || return 1
    test_cli_availability "$venv_editable" || return 1
    test_version_command "$venv_editable" || return 1
    test_help_command "$venv_editable" || return 1
    test_module_imports "$venv_editable" || return 1
    test_dependencies "$venv_editable" || return 1
    test_project_init "$venv_editable" "$test_dir" || return 1
    test_agents_generation "$venv_editable" "$test_dir" || return 1
    
    # Test wheel installation (if dist exists)
    if [ -d "$PROJECT_ROOT/dist" ] && [ "$(ls -A $PROJECT_ROOT/dist/*.whl 2>/dev/null)" ]; then
        log_info "Testing wheel installation..."
        local venv_wheel="$test_dir/venv_wheel"
        test_venv_creation "$python_cmd" "$venv_wheel"
        test_package_installation "$venv_wheel" "wheel"
        test_cli_availability "$venv_wheel"
        test_version_command "$venv_wheel"
    else
        log_warning "No wheel files found, skipping wheel installation test"
    fi
    
    # Cleanup
    log_info "Cleaning up test directory: $test_dir"
    rm -rf "$test_dir"
    
    echo ""
    log_success "All tests completed for Python $python_version"
    echo ""
}

# Main execution
main() {
    echo ""
    echo "=================================================="
    echo "  AGOY Agent Installation Verification"
    echo "=================================================="
    echo ""
    
    log_info "Project root: $PROJECT_ROOT"
    
    # Detect available Python versions
    local python_versions=()
    
    for py_cmd in python3.9 python3.10 python3.11 python3.12 python3 python; do
        if command -v $py_cmd &> /dev/null; then
            local version=$($py_cmd --version 2>&1 | awk '{print $2}')
            local major=$(echo $version | cut -d. -f1)
            local minor=$(echo $version | cut -d. -f2)
            
            if [ "$major" -eq 3 ] && [ "$minor" -ge 9 ]; then
                # Check if this version is already added
                local already_added=false
                for added_version in "${python_versions[@]}"; do
                    if [ "$added_version" = "$py_cmd" ]; then
                        already_added=true
                        break
                    fi
                done
                
                if ! $already_added; then
                    python_versions+=("$py_cmd")
                    log_info "Found: $py_cmd ($version)"
                fi
            fi
        fi
    done
    
    if [ ${#python_versions[@]} -eq 0 ]; then
        log_error "No compatible Python version (>= 3.9) found"
        exit 1
    fi
    
    echo ""
    log_info "Testing ${#python_versions[@]} Python version(s)"
    echo ""
    
    # Run test suite for each Python version
    for py_cmd in "${python_versions[@]}"; do
        run_test_suite "$py_cmd"
        echo ""
    done
    
    # Print summary
    echo ""
    echo "=================================================="
    echo "  Test Summary"
    echo "=================================================="
    echo ""
    echo "Total Tests:  $TOTAL_TESTS"
    echo -e "${GREEN}Passed:       $PASSED_TESTS${NC}"
    echo -e "${RED}Failed:       $FAILED_TESTS${NC}"
    echo ""
    
    if [ $FAILED_TESTS -eq 0 ]; then
        log_success "All tests passed! Installation verification complete."
        exit 0
    else
        log_error "Some tests failed. Please review the output above."
        exit 1
    fi
}

# Run main function
main "$@"
