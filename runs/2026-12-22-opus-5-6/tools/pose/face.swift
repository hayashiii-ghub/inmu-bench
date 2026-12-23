import Vision
import AppKit
import Foundation
// 顔ごとに 向き(roll,yaw,pitch 度)・枠・口の開き を出す
let a = CommandLine.arguments
for n in Int(a[2])!...Int(a[3])! {
  let url = URL(fileURLWithPath: a[1] + String(format: "/%04d.jpg", n))
  let r = VNDetectFaceLandmarksRequest()
  try? VNImageRequestHandler(url: url).perform([r])
  var o: [[Double]] = []
  for f in r.results ?? [] {
    let b = f.boundingBox; var m = -1.0
    if let l = f.landmarks?.innerLips?.normalizedPoints, l.count > 3 { let ys = l.map{$0.y}, xs = l.map{$0.x}; m = Double(ys.max()!-ys.min()!)*Double(b.height*720)/max(1,Double(xs.max()!-xs.min()!)*Double(b.width*1280)) }
    let dg = { (v: NSNumber?) -> Double in ((v?.doubleValue ?? 0)*1800 / .pi).rounded()/10 }
    o.append([(Double(b.midX)*1280).rounded(), ((1-Double(b.midY))*720).rounded(), (Double(b.width)*1280).rounded(), dg(f.roll), dg(f.yaw), dg(f.pitch), (m*100).rounded()/100, Double(f.confidence)])
  }
  let js = try! JSONSerialization.data(withJSONObject: ["n": n, "f": o], options: [.sortedKeys]); print(String(data: js, encoding: .utf8)!)
}
