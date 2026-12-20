#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
swiftlint lint --quiet --strict --no-cache Reader ReaderTests
out=$(mktemp -d "${TMPDIR:-/tmp}/Reader.XXXXXX")
echo "Result bundle: $out/Reader.xcresult"
args=(-project Reader.xcodeproj -scheme Reader -destination "${DESTINATION:-platform=macOS}" -enableCodeCoverage YES -resultBundlePath "$out/Reader.xcresult")
xcodebuild test "${args[@]}" -quiet
xcrun xccov view --report --json "$out/Reader.xcresult" | python3 check-coverage.py "${PRODUCT_NAME_FOR_COVERAGE:-Reader.app}" "${MIN_COVERAGE:-75}"
