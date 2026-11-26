#!/usr/bin/env bash
set -e
demo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
exec bash "$demo/run.sh" "${1:---headless}" --build-if-needed "${@:2}"
