#!/usr/bin/env bash

# Source colors safely
SCRIPT_LIB_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" &> /dev/null && pwd)"
source "$SCRIPT_LIB_DIR/colors.sh"

log_info() {
    echo -e "${COLOR_BLUE}[INFO]${COLOR_RESET} $1"
}

log_success() {
    echo -e "${COLOR_GREEN}[SUCCESS]${COLOR_RESET} $1"
}

log_warn() {
    echo -e "${COLOR_YELLOW}[WARN]${COLOR_RESET} $1"
}

log_error() {
    echo -e "${COLOR_RED}[ERROR]${COLOR_RESET} $1" >&2
}

# Ensure command runs from project root regardless of where it is invoked
navigate_to_root() {
    local root_dir
    root_dir="$(cd "$SCRIPT_LIB_DIR/../.." &> /dev/null && pwd)"
    cd "$root_dir" || {
        log_error "Failed to switch to project root directory: $root_dir"
        exit 1
    }
}
