// Times everyday file jobs using only what macOS ships with.
// Usage: filejobs photo.heic [runs]   Writes to a temporary folder and removes it at the end.
import Foundation
import AppKit
import Quartz
import Vision
import UniformTypeIdentifiers

setvbuf(stdout, nil, _IONBF, 0)
guard CommandLine.arguments.count > 1 else { print("usage: filejobs photo.heic [runs]"); exit(1) }
let runs = CommandLine.arguments.count > 2 ? Int(CommandLine.arguments[2])! : 7
let fm = FileManager.default
let dir = fm.temporaryDirectory.appendingPathComponent("filejobs-" + UUID().uuidString)
try fm.createDirectory(at: dir, withIntermediateDirectories: true)
defer { try? fm.removeItem(at: dir) }
func at(_ n: String) -> URL { dir.appendingPathComponent(n) }
func kb(_ u: URL) -> Int { let a = try! fm.attributesOfItem(atPath: u.path); return (a[.size] as! Int) / 1000 }

func load(_ u: URL, maxSide: Int? = nil) -> CGImage {
  let s = CGImageSourceCreateWithURL(u as CFURL, nil)!
  guard let m = maxSide else { return CGImageSourceCreateImageAtIndex(s, 0, nil)! }
  return CGImageSourceCreateThumbnailAtIndex(s, 0, [kCGImageSourceCreateThumbnailFromImageAlways: true, kCGImageSourceThumbnailMaxPixelSize: m, kCGImageSourceCreateThumbnailWithTransform: true] as CFDictionary)!
}
func encode(_ i: CGImage, _ t: UTType, _ q: Double) -> Data {
  let d = NSMutableData(); let o = CGImageDestinationCreateWithData(d, t.identifier as CFString, 1, nil)!
  CGImageDestinationAddImage(o, i, [kCGImageDestinationLossyCompressionQuality: q] as CFDictionary)
  precondition(CGImageDestinationFinalize(o)); return d as Data
}
func sh(_ p: String, _ a: [String]) { let t = Process(); t.executableURL = URL(fileURLWithPath: p); t.arguments = a; try! t.run(); t.waitUntilExit(); precondition(t.terminationStatus == 0) }

// Source files: a photo at iPhone size (longest side 4,032), a folder of three, three one-page PDFs, a page of text as an image.
let photo = at("photo.heic"); let big = load(URL(fileURLWithPath: CommandLine.arguments[1]), maxSide: 4032)
try encode(big, .heic, 0.9).write(to: photo)
let folder = at("folder"); try fm.createDirectory(at: folder, withIntermediateDirectories: true)
for i in 1...3 { try fm.copyItem(at: photo, to: folder.appendingPathComponent("p\(i).heic")) }
var words: [String] = []
for i in 1...30 { let n: Int = 1000 + i * 37; words.append("Line \(i): invoice number \(n) is due on the fifth of March.") }
let page = NSImage(size: NSSize(width: 1240, height: 1754), flipped: true) { r in
  NSColor.white.setFill(); r.fill()
  (words.joined(separator: "\n") as NSString).draw(in: r.insetBy(dx: 80, dy: 80), withAttributes: [.font: NSFont.systemFont(ofSize: 28), .foregroundColor: NSColor.black]); return true }
let shot = page.cgImage(forProposedRect: nil, context: nil, hints: nil)!
for i in 1...3 { let d = PDFDocument(); d.insert(PDFPage(image: NSImage(cgImage: big, size: NSSize(width: 595, height: 446)))!, at: 0); precondition(d.write(to: at("in\(i).pdf"))) }
print("photo \(big.width)x\(big.height), \(kb(photo)) KB; one-page photo PDF \(kb(at("in1.pdf"))) KB")

func usage() -> Double { var s = rusage(), c = rusage(); getrusage(RUSAGE_SELF, &s); getrusage(RUSAGE_CHILDREN, &c)
  var ms = 0.0
  for t in [s.ru_utime, s.ru_stime, c.ru_utime, c.ru_stime] { ms += Double(t.tv_sec) * 1000; ms += Double(t.tv_usec) / 1000 }
  return ms }
func time(_ name: String, _ job: (Int) -> String) {
  var w: [Double] = [], c: [Double] = [], note = ""
  for i in 0..<runs { autoreleasepool { let c0 = usage(), t = DispatchTime.now().uptimeNanoseconds; note = job(i); w.append(Double(DispatchTime.now().uptimeNanoseconds - t) / 1e6); c.append(usage() - c0) } }
  let s = w.sorted(), cs = c.sorted()
  print(String(format: "%@ | first %.0f ms | median %.0f | max %.0f | processor median %.0f | %@", name.padding(toLength: 26, withPad: " ", startingAt: 0), w[0], s[runs / 2], s[runs - 1], cs[runs / 2], note))
}

time("zip folder of 3 photos") { i in let o = at("z\(i).zip"); sh("/usr/bin/ditto", ["-c", "-k", "--keepParent", folder.path, o.path]); return "\(kb(o)) KB" }
time("unzip it") { i in let o = at("u\(i)"); sh("/usr/bin/ditto", ["-x", "-k", at("z0.zip").path, o.path]); return "\(try! fm.contentsOfDirectory(atPath: o.appendingPathComponent("folder").path).count) files" }
time("photo to JPEG") { i in let o = at("a\(i).jpg"); try! encode(load(photo), .jpeg, 0.8).write(to: o); return "\(kb(o)) KB" }
time("photo to under 500 KB") { i in
  let img = load(photo), o = at("s\(i).jpg"); var side = max(img.width, img.height), best: Data?
  while best == nil { let im = side == max(img.width, img.height) ? img : load(photo, maxSide: side); var lo = 0.4, hi = 0.9
    let low = encode(im, .jpeg, lo); if low.count < 500_000 { best = low; for _ in 0..<4 { let q = (lo + hi) / 2, d = encode(im, .jpeg, q); if d.count < 500_000 { best = d; lo = q } else { hi = q } } } else { side = side * 3 / 4 } }
  try! best!.write(to: o); return "\(kb(o)) KB, longest side \(side)" }
time("photo to PDF") { i in let d = PDFDocument(), o = at("p\(i).pdf"); d.insert(PDFPage(image: NSImage(contentsOf: photo)!)!, at: 0); precondition(d.write(to: o)); return "\(kb(o)) KB, \(PDFDocument(url: o)!.pageCount) page" }
time("merge 3 PDFs") { i in let d = PDFDocument(), o = at("m\(i).pdf"); for n in 1...3 { d.insert(PDFDocument(url: at("in\(n).pdf"))!.page(at: 0)!, at: d.pageCount) }; precondition(d.write(to: o)); return "\(PDFDocument(url: o)!.pageCount) pages" }
time("shrink a PDF") { i in let o = at("q\(i).pdf"), src = CGPDFDocument(at("in1.pdf") as CFURL)!, f = QuartzFilter(url: URL(fileURLWithPath: "/System/Library/Filters/Reduce File Size.qfilter"))!
  let g = CGContext(o as CFURL, mediaBox: nil, nil)!; precondition(f.apply(to: g))
  for n in 1...src.numberOfPages { let p = src.page(at: n)!; var b = p.getBoxRect(.mediaBox); g.beginPage(mediaBox: &b); g.drawPDFPage(p); g.endPage() }; g.closePDF(); return "\(kb(at("in1.pdf"))) KB to \(kb(o)) KB" }
time("copy text from an image") { _ in let r = VNRecognizeTextRequest(); r.recognitionLevel = .accurate; try! VNImageRequestHandler(cgImage: shot).perform([r])
  let got = Set(r.results!.map { $0.topCandidates(1)[0].string }); return "\(words.filter(got.contains).count)/\(words.count) lines exactly right" }
