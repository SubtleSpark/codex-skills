#!/usr/bin/env bash
set -euo pipefail

class_name="$1"
shift
build_dir="$(mktemp -d)"
trap 'rm -rf "$build_dir"' EXIT

javac -d "$build_dir" "$(dirname "$0")/$class_name.java"
java -cp "$build_dir" "$class_name" "$@"
