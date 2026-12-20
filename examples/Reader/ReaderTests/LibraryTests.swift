import XCTest
@testable import Reader

final class LibraryTests: XCTestCase {
    let library = Library(titles: ["Swift Testing", "iOS Architecture", "SwiftUI Layout"])

    func testBlankInputShowsEveryBook() {
        XCTAssertEqual(library.matches("  "), library.titles)
    }

    func testSearchTrimsSpacesAndIgnoresCase() {
        XCTAssertEqual(library.matches(" swift "), ["Swift Testing", "SwiftUI Layout"])
    }

    func testMissingTitleProducesAnEmptyResult() {
        XCTAssertTrue(library.matches("Database").isEmpty)
    }
}
