#!/usr/bin/env bash

# README
# *=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*
# This script is for adding a `.gitkeep` file to a
# specific directory or subdirectories that are empty
# and contain nothing that is tracked by git. This is
# often useful for keeping directories in version control
# even if they don't necessarily contain any files.
#
# Current File: add_gitkeep.sh
# Commands: --deep | -d, --single | -s, --help | -h
# *=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
source "$SCRIPT_DIR/logs.sh"

read -r -d '' GITKEEP_CONTENT <<'EOF' || true
*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=
.gitkeep

This is a .gitkeep file. It's meant for git to
pick up folders that exist but don't have any
content within them. Please delete this file
when you are working within the folder this
file exists within.
*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=
EOF


set -e

info "Running gitkeep script and adding .gitkeep files..."

show_help() {
    echo "Usage: $0 [--deep | -d] [--single | -s] [--help | -h]"
    echo "  --deep, -d: Add .gitkeep to all subdirectories."
    echo "  --single, -s: Add .gitkeep to only the current directory."
    exit 1
}


check_git_if_empty() {
	local dir="$1"
	[ -z "$(git ls-files "$dir")" ] && return 0 || return 1 # NOTE: Return 0 if empty, 1 if not.
}


add_gitkeep() {
	local target_dir="$1"
	if check_git_if_empty "$target_dir"; then
		info "Adding .gitkeep to $target_dir"
		echo "$GITKEEP_CONTENT" > "$target_dir/.gitkeep"
	else
		info "Skipping .gitkeep for $target_dir, this directory already is tracked by git!"
	fi
}


if [ -z "$1" ] || [ "$1" = "--help" ] || [ "$1" = "-h" ]; then
    show_help
    exit 0
fi


while [[ "$#" -gt 0 ]]; do
   case $1 in
      --deep | -d)
      target_dir="${2:-.}"
      target_dir="${target_dir//\\//}" # NOTE: Convert windows-style path to unix-style (cross-compat)
      info "Adding .gitkeep to all subdirectories in folder $2"
      find "$target_dir" -type d -not -name '.*' -not -path '*/.*' | while read -r sub_dir; do
          add_gitkeep "$sub_dir"
      done
      shift 2
      ;;
      --single | -s)
      target_dir="${2:-.}"
      target_dir="${target_dir//\\//}" # NOTE: Convert windows-style path to unix-style (cross-compat)
      info "Adding .gitkeep to the current folder $2"
      add_gitkeep "$target_dir"
      shift 2
      ;;
      *)
      info "Invalid option, got: $1"
      show_help
      exit 1
      ;;
   esac

   info "Done! This script has completed successfully, happy coding!"
done
