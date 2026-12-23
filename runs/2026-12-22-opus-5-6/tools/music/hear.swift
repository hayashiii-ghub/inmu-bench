import AVFoundation
import Foundation
import Speech
@main struct M {
  static func main() async throws {
    
    let loc = await SpeechTranscriber.supportedLocale(equivalentTo: Locale(identifier: "ja-JP")) ?? Locale(identifier: "ja_JP"); 
    let t = SpeechTranscriber(locale: loc, transcriptionOptions: [], reportingOptions: [.alternativeTranscriptions], attributeOptions: [.audioTimeRange])
    _ = try await AssetInventory.reserve(locale: loc); let st = await AssetInventory.status(forModules: [t])
    guard st == .installed else { return }
    let a = SpeechAnalyzer(modules: [t]), f = try AVAudioFile(forReading: URL(fileURLWithPath: CommandLine.arguments[1]))
    let job = Task { for try await r in t.results { if CommandLine.arguments.count > 2 { print(r.text.runs.map { u in (u.audioTimeRange.map { String(format: "%.2f", $0.start.seconds) } ?? "") + String(r.text[u.range].characters) }.joined(separator: " ")) } else { print(([r.text] + r.alternatives.prefix(4)).map { String($0.characters) }.joined(separator: " / ")) } } }
    if let e = try await a.analyzeSequence(from: f) { try await a.finalizeAndFinish(through: e) } else { await a.cancelAndFinishNow() }
    try await job.value
  }
}
