# Contributing

Create a branch from current `main`. In your pull request, summarize the intended reader experience and include previews for both themes when changing the profile. Keep the introduction about engineering skills. Use the existing writing and contact sections for links.

## Verify the profile

Run `python3 .github/check_profile.py` from the repository root. Check the README at a narrow width, with a dark background and with reduced motion enabled. Encode commas in the icon list as `%2C` in a `srcset` so GitHub keeps every icon.

The [calendar workflow](.github/workflows/profile-3d.yml) generates preview images for relevant pull requests. After merge and on a daily schedule, it refreshes the output branch. Change the [palette](.github/calendar.json) in a pull request. The output images are generated files.

## Verify the Swift example

Use a Mac with Xcode, SwiftLint and Python 3. Run `./examples/Reader/verify.sh` to lint the code, run XCTest and check the coverage threshold. The [example guide](examples/Reader/README.md) includes simulator settings and a negative coverage test.

## Versioning

Use the merged commit to identify a profile revision. Record changes to the example's supported toolchain, test contract or coverage gate under [Unreleased](CHANGELOG.md#unreleased). Routine calendar refreshes need no entry. If the example is distributed separately, record its tag and toolchain with the release.
