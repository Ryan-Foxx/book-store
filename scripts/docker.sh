#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"

if [[ -f "$SCRIPT_DIR/lib/utils.sh" ]]; then
    source "$SCRIPT_DIR/lib/utils.sh"
fi

usage() {
    cat <<'EOF'
Usage:
  scripts/docker.sh <dev|prod> [docker-compose arguments...]

Examples:
  scripts/docker.sh dev up -d --build
  scripts/docker.sh dev logs -f backend
  scripts/docker.sh dev exec backend pytest
  scripts/docker.sh prod ps
  scripts/docker.sh prod down -v --remove-orphans
EOF
}

error() {
    if declare -F log_error >/dev/null; then
        log_error "$1"
    else
        printf '[ERROR] %s\n' "$1" >&2
    fi
}

info() {
    if declare -F log_info >/dev/null; then
        log_info "$1"
    else
        printf '[INFO] %s\n' "$1"
    fi
}

if [[ $# -lt 2 ]]; then
    usage
    exit 2
fi

environment="$1"
shift 1

case "$environment" in
    dev)
        compose_file="docker-compose.dev.yml"
        env_file="./envs/.env.compose.dev"
        ;;
    prod)
        compose_file="docker-compose.prod.yml"
        env_file="./envs/.env.compose.prod"
        ;;
    *)
        error "Invalid environment: $environment. Use 'dev' or 'prod'."
        usage
        exit 2
        ;;
esac

cd "$PROJECT_ROOT"

if [[ ! -f "$compose_file" ]]; then
    error "Compose file not found: $PROJECT_ROOT/$compose_file"
    exit 1
fi

if [[ ! -f "$env_file" ]]; then
    error "Environment file not found: $PROJECT_ROOT/$env_file"
    exit 1
fi

if docker compose version >/dev/null 2>&1; then
    compose_command=(docker compose)
elif command -v docker-compose >/dev/null 2>&1; then
    compose_command=(docker-compose)
else
    error "Neither 'docker compose' nor 'docker-compose' is available."
    exit 1
fi

info "Executing: ${compose_command[*]} -f $compose_file --env-file $env_file $*"

"${compose_command[@]}" \
    -f "$compose_file" \
    --env-file "$env_file" \
    "$@"
