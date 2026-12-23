import Vision
import AppKit
import Foundation
// 引数: 画像フォルダ 開始コマ 終了コマ → 1行1コマのJSON（全員分の2D関節）
let a = CommandLine.arguments
let names: [(VNHumanBodyPoseObservation.JointName, String)] = [(.nose,"nose"),(.leftEye,"le"),(.rightEye,"re"),(.leftEar,"lea"),(.rightEar,"rea"),(.neck,"neck"),(.leftShoulder,"ls"),(.rightShoulder,"rs"),(.leftElbow,"lel"),(.rightElbow,"rel"),(.leftWrist,"lw"),(.rightWrist,"rw"),(.root,"root"),(.leftHip,"lh"),(.rightHip,"rh"),(.leftKnee,"lk"),(.rightKnee,"rk"),(.leftAnkle,"la"),(.rightAnkle,"ra")]
for n in Int(a[2])!...Int(a[3])! {
  let url = URL(fileURLWithPath: a[1] + String(format: "/%04d.jpg", n))
  let r = VNDetectHumanBodyPoseRequest()
  try! VNImageRequestHandler(url: url).perform([r])
  var ppl: [[String: [Double]]] = []
  for o in r.results ?? [] {
    var d: [String: [Double]] = [:]
    for (j, k) in names { if let p = try? o.recognizedPoint(j), p.confidence > 0.05 { d[k] = [(p.location.x*1280).rounded(), ((1-p.location.y)*720).rounded(), (Double(p.confidence)*100).rounded()/100] } }
    ppl.append(d)
  }
  let js = try! JSONSerialization.data(withJSONObject: ["n": n, "p": ppl], options: [.sortedKeys])
  print(String(data: js, encoding: .utf8)!)
}
