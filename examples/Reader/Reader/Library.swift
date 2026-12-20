import Foundation

struct Library {
    let titles: [String]

    func matches(_ input: String) -> [String] {
        let term = input.trimmingCharacters(in: .whitespacesAndNewlines)
        guard !term.isEmpty else { return titles }
        return titles.filter { $0.localizedCaseInsensitiveContains(term) }
    }
}
