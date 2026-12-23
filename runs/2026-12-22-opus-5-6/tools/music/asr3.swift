import AVFoundation
import Foundation
import Speech
@main struct M {
  static func main() async throws {
    print("入っている言語:", await SpeechTranscriber.installedLocales.map(\.identifier).sorted())
    let loc = await SpeechTranscriber.supportedLocale(equivalentTo: Locale(identifier: "ja-JP")) ?? Locale(identifier: "ja_JP"); print("使う言語:", loc.identifier)
    let t = SpeechTranscriber(locale: loc, transcriptionOptions: [], reportingOptions: [], attributeOptions: [.audioTimeRange])
    print("予約:", try await AssetInventory.reserve(locale: loc)); let req = try await AssetInventory.assetInstallationRequest(supporting: [t]); print("追加の取り込みが要るか:", req != nil)
    let st = await AssetInventory.status(forModules: [t]); print("状態:", st)
    guard st == .installed else { return }
    let a = SpeechAnalyzer(modules: [t]), f = try AVAudioFile(forReading: URL(fileURLWithPath: CommandLine.arguments[1]))
    let job = Task { for try await r in t.results { for run in r.text.runs { let s = String(r.text[run.range].characters); if let g = run.audioTimeRange { print(String(format: "%.2f-%.2f ", g.start.seconds, g.end.seconds) + s) } else { print("- " + s) } } } }
    if let e = try await a.analyzeSequence(from: f) { try await a.finalizeAndFinish(through: e) } else { await a.cancelAndFinishNow() }
    try await job.value
  }
}
