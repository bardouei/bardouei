# Sadegh Bardouei

**iOS Engineer · Tehran, Iran**

[Explore the interactive iOS story](https://bardouei.space/story/) · [Résumé (PDF)](https://bardouei.space/Mohammad-Sadegh-Bardouei-Software-Engineer.pdf) · [Swift tests](https://github.com/bardouei/TCA-architecture-modular/blob/main/Packages/AppFeature/Tests/AppFeatureTests/Features/Catalog/CatalogFeatureTests.swift)

I build iOS and macOS apps for video playback, real-time calls, indoor mapping, and on-device processing. I’ve spent over eight years building software, from healthcare apps to telepresence robots.

At Namava, I managed a five-person iOS team and worked on playback, downloads, and offline viewing for an app used by 300,000 people.

At Feedar, I designed the architecture connecting operators and robots and implemented WebRTC calls. I built two apps that share Swift packages for map geometry and networking.

- **Feedar Scan** uses SwiftUI, TCA, RoomPlan, and LiDAR to capture and upload 3D floor plans from an iPhone.
- **Feedar Map Studio** lets operators compare 3D scans, measure distances on floor plans, and set robot waypoints. I built the macOS app with SwiftUI, TCA, AppKit, and SceneKit.

## Selected work

### [Modular TCA App](https://github.com/bardouei/TCA-architecture-modular)

A SwiftUI app and an App Clip built with eight Swift packages. The [five shared packages](https://github.com/bardouei/TCA-architecture-modular/tree/main/Packages) and the design system work without TCA. I use TCA in the two feature packages to coordinate state and effects. The [catalog tests](https://github.com/bardouei/TCA-architecture-modular/blob/main/Packages/AppFeature/Tests/AppFeatureTests/Features/Catalog/CatalogFeatureTests.swift) show how I use a controllable clock to verify that typing a new query cancels an earlier search.

[Package coverage](https://github.com/bardouei/TCA-architecture-modular/blob/main/COVERAGE.md) · [Try two typing speeds](https://bardouei.space/notes/modular-tca/)

### [MeinZahn for iOS](https://bardouei.space/meinzahn/en/)

I built an offline SwiftUI app that guides families through brushing, flossing and rinsing. Each profile has its own calendar and reminders. A session that starts before midnight and ends the next day still counts toward the day it began. I covered that behavior with XCTest.

### [I2TOCR](https://github.com/i2tOCR/i2tocr-iOS)

The SwiftUI app can read text on the device with Apple Vision and keep scan history in SwiftData. The free web app lets you choose between processing an image in your browser and sending it to the OCR service.

[Try the web app](https://bardouei.space/i2t/) · [Web source](https://github.com/i2tOCR/i2tocr-Web) · [OCR service](https://github.com/i2tOCR/i2tocr-OCR)

## Writing

- [Designing a modular iOS app with TCA](https://medium.com/@sadegh.bardouei/building-a-scalable-ios-application-with-the-composable-architecture-tca-and-modular-design-cad98ab99865)
- [Building an iOS CI/CD pipeline with GitHub Actions and Fastlane](https://medium.com/@sadegh.bardouei/building-a-production-ready-ios-ci-cd-pipeline-with-github-actions-fastlane-swiftlint-and-test-3799f1b9dbb6) · [Run the Reader coverage check](examples/Reader/)

[Portfolio](https://bardouei.space/) · [LinkedIn](https://www.linkedin.com/in/sadegh-bardouei/) · [Medium](https://medium.com/@sadegh.bardouei)
