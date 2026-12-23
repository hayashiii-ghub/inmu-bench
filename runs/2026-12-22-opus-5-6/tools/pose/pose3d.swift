import Vision
import AppKit
import Foundation
import simd
// 引数: 画像フォルダ 開始 終了。2Dで見つけた人ごとに切り抜き、3D関節（腰が原点・m）とカメラ位置を出す
let a = CommandLine.arguments
let n2: [(VNHumanBodyPoseObservation.JointName, String)] = [(.nose,"nose"),(.leftEye,"le"),(.rightEye,"re"),(.leftEar,"lea"),(.rightEar,"rea"),(.neck,"neck"),(.leftShoulder,"ls"),(.rightShoulder,"rs"),(.leftElbow,"lel"),(.rightElbow,"rel"),(.leftWrist,"lw"),(.rightWrist,"rw"),(.root,"root"),(.leftHip,"lh"),(.rightHip,"rh"),(.leftKnee,"lk"),(.rightKnee,"rk"),(.leftAnkle,"la"),(.rightAnkle,"ra")]
let n3: [(VNHumanBodyPose3DObservation.JointName, String)] = [(.topHead,"top"),(.centerHead,"head"),(.centerShoulder,"neck"),(.leftShoulder,"ls"),(.rightShoulder,"rs"),(.leftElbow,"lel"),(.rightElbow,"rel"),(.leftWrist,"lw"),(.rightWrist,"rw"),(.spine,"spine"),(.root,"root"),(.leftHip,"lh"),(.rightHip,"rh"),(.leftKnee,"lk"),(.rightKnee,"rk"),(.leftAnkle,"la"),(.rightAnkle,"ra")]
func r3(_ v: Float) -> Double { (Double(v)*1000).rounded()/1000 }
for n in Int(a[2])!...Int(a[3])! {
  let url = URL(fileURLWithPath: a[1] + String(format: "/%04d.jpg", n))
  guard let img = NSImage(contentsOf: url)?.cgImage(forProposedRect: nil, context: nil, hints: nil) else { continue }
  let W = Double(img.width), H = Double(img.height)
  let r = VNDetectHumanBodyPoseRequest()
  try? VNImageRequestHandler(cgImage: img).perform([r])
  var ppl: [[String: Any]] = []
  for o in r.results ?? [] {
    var d: [String: [Double]] = [:]; var xs: [Double] = [], ys: [Double] = []
    for (j, k) in n2 { if let p = try? o.recognizedPoint(j), p.confidence > 0.05 {
      let x = Double(p.location.x)*W, y = (1-Double(p.location.y))*H
      d[k] = [(x*10).rounded()/10, (y*10).rounded()/10, (Double(p.confidence)*100).rounded()/100]; if p.confidence > 0.25 { xs.append(x); ys.append(y) } } }
    var e: [String: Any] = ["d2": d]
    if xs.count >= 6 {
      let bw = xs.max()!-xs.min()!, bh = ys.max()!-ys.min()!, m = 0.12*max(bw, bh)
      let rc = CGRect(x: xs.min()!-m, y: ys.min()!-m*1.3, width: bw+2*m, height: bh+m*2.5).intersection(CGRect(x: 0, y: 0, width: W, height: H))
      if let c = img.cropping(to: rc) {
        let q = VNDetectHumanBodyPose3DRequest()
        try? VNImageRequestHandler(cgImage: c).perform([q])
        if let b = q.results?.first {
          var t: [String: [Double]] = [:], im: [String: [Double]] = [:]
          for (j, k) in n3 { if let p = try? b.recognizedPoint(j) { let c3 = p.position.columns.3; t[k] = [r3(c3.x), r3(c3.y), r3(c3.z)] }
            if let ip = try? b.pointInImage(j) { im[k] = [((Double(ip.x)*rc.width+rc.minX)*10).rounded()/10, (((1-Double(ip.y))*rc.height+rc.minY)*10).rounded()/10] } }
          let m4 = b.cameraOriginMatrix
          e["d3"] = t; e["im"] = im; e["h"] = r3(b.bodyHeight)
          e["cam"] = [m4.columns.0, m4.columns.1, m4.columns.2, m4.columns.3].map { [r3($0.x), r3($0.y), r3($0.z)] }
        }
      }
    }
    ppl.append(e)
  }
  let js = try! JSONSerialization.data(withJSONObject: ["n": n, "p": ppl], options: [.sortedKeys])
  print(String(data: js, encoding: .utf8)!)
}
