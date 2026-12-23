import Vision
import AppKit
import Foundation
// 顔ごとの目印の点（画面の px, 1914x1076）を全部出す
let a = CommandLine.arguments, W = 1914.0, H = 1076.0
for n in Int(a[2])!...Int(a[3])! {
  let r = VNDetectFaceLandmarksRequest(); r.constellation = .constellation76Points
  try? VNImageRequestHandler(url: URL(fileURLWithPath: a[1] + String(format: "/%04d.jpg", n))).perform([r])
  var o: [[String: Any]] = []
  for f in r.results ?? [] {
    guard let l = f.landmarks else { continue }
    let P = { (q: VNFaceLandmarkRegion2D?) -> [[Double]] in (q?.pointsInImage(imageSize: CGSize(width: W, height: H)) ?? []).map { [(Double($0.x)*10).rounded()/10, ((H-Double($0.y))*10).rounded()/10] } }
    let b = f.boundingBox
    o.append(["box": [Double(b.minX)*W, (1-Double(b.maxY))*H, Double(b.width)*W, Double(b.height)*H].map{$0.rounded()}, "c": Double(f.confidence), "face": P(l.faceContour), "le": P(l.leftEye), "re": P(l.rightEye), "lb": P(l.leftEyebrow), "rb": P(l.rightEyebrow), "nose": P(l.nose), "crest": P(l.noseCrest), "ol": P(l.outerLips), "il": P(l.innerLips), "lp": P(l.leftPupil), "rp": P(l.rightPupil), "yaw": f.yaw?.doubleValue ?? 0, "roll": f.roll?.doubleValue ?? 0, "pitch": f.pitch?.doubleValue ?? 0])
  }
  print(String(data: try! JSONSerialization.data(withJSONObject: ["n": n, "f": o], options: [.sortedKeys]), encoding: .utf8)!)
}
