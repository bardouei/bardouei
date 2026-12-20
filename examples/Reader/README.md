# Reader

A small SwiftUI search app with three XCTest cases. The script runs SwiftLint, tests the shared scheme and checks product line coverage. Each run prints the path to its own result bundle.

With Xcode, SwiftLint and Python 3 installed on macOS, run these commands from this directory. The default destination is the local Mac. For iOS, substitute a simulator available on your machine.

```sh
./verify.sh
DESTINATION='platform=iOS Simulator,name=iPhone 17' ./verify.sh
```

With fastlane installed, `fastlane ios verify` invokes the same script. To see the check stop on a missing product, run the following command and expect a nonzero exit code.

```sh
PRODUCT_NAME_FOR_COVERAGE=Missing.app ./verify.sh
```

The check requires exactly one Reader.app target with executable lines. Set MIN_COVERAGE to a percentage from 0 through 100 to override the default of 75. A passing result says which lines ran. It does not measure assertion quality or validate the interface.
