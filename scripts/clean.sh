#!/usr/bin/env bash
set -euo pipefail

# Resolve the script directory and load shared utilities.
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/lib/utils.sh"

# Always run from the project root.
navigate_to_root

log_info "Cleaning all __pycache__ directories in the project..."

find . -type d -name "__pycache__" -prune -exec rm -rf -- {} +

log_success "Cleanup completed successfully."
