import SwiftUI

@main
struct ReaderApp: App {
    private let library = Library(titles: ["Swift Testing", "iOS Architecture", "SwiftUI Layout"])
    @State private var query = ""

    var body: some Scene {
        WindowGroup {
            NavigationStack {
                List(library.matches(query), id: \.self) { title in
                    Text(title)
                }
                .navigationTitle("Reading list")
                .searchable(text: $query)
            }
        }
    }
}
