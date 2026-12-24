import Foundation
import Speech
import AVFoundation
setvbuf(stdout, nil, _IONBF, 0)
func rss() -> Double { var i = task_vm_info_data_t(); var c = mach_msg_type_number_t(MemoryLayout<task_vm_info_data_t>.size/MemoryLayout<natural_t>.size)
  _ = withUnsafeMutablePointer(to:&i){ $0.withMemoryRebound(to: integer_t.self, capacity: Int(c)){ task_info(mach_task_self_, task_flavor_t(TASK_VM_INFO), $0, &c) } }
  return Double(i.phys_footprint)/1e6 }
let loc = Locale(identifier: CommandLine.arguments[1])
let mode = CommandLine.arguments[2]
let files = Array(CommandLine.arguments.dropFirst(3))
final class Log: @unchecked Sendable { let l = NSLock(); var rows:[(Date,String,Bool)] = []; func add(_ s:String,_ f:Bool){ l.withLock{ rows.append((Date(),s,f)) } } }
func run(_ path:String) async throws {
  let log = Log()
  let module: any SpeechModule
  let consume: Task<Void,Error>
  if mode == "dict" {
    let t = DictationTranscriber(locale: loc, preset: .progressiveShortDictation); module = t
    consume = Task { for try await r in t.results { log.add(String(r.text.characters), r.isFinal) } }
  } else {
    let opts: Set<SpeechTranscriber.ReportingOption> = mode == "fast" ? [.volatileResults,.fastResults] : mode == "vol" ? [.volatileResults] : []
    let t = SpeechTranscriber(locale: loc, transcriptionOptions: [], reportingOptions: opts, attributeOptions: []); module = t
    consume = Task { for try await r in t.results { log.add(String(r.text.characters), r.isFinal) } }
  }
  let t0 = Date()
  let an = SpeechAnalyzer(modules:[module], options: .init(priority: .userInitiated, modelRetention: .processLifetime))
  let fmt = await SpeechAnalyzer.bestAvailableAudioFormat(compatibleWith:[module])!
  try await an.prepareToAnalyze(in: fmt)
  let prep = Date().timeIntervalSince(t0)
  let f = try AVAudioFile(forReading: URL(fileURLWithPath:path), commonFormat: fmt.commonFormat, interleaved: fmt.isInterleaved)
  let (st, cont) = AsyncStream<AnalyzerInput>.makeStream()
  try await an.start(inputSequence: st)
  let start = Date(); let chunk = AVAudioFrameCount(fmt.sampleRate/10); var n = 0
  while f.framePosition < f.length {
    let b = AVAudioPCMBuffer(pcmFormat: f.processingFormat, frameCapacity: chunk)!; try f.read(into:b, frameCount: chunk)
    n += 1
    let due = start.addingTimeInterval(Double(n)*0.1) // chunk becomes available when it has been spoken
    let w = due.timeIntervalSinceNow; if w > 0 { try await Task.sleep(nanoseconds: UInt64(w*1e9)) }
    cont.yield(AnalyzerInput(buffer:b))
  }
  let dur = Double(f.length)/f.fileFormat.sampleRate
  let end = Date(); cont.finish()
  try await an.finalizeAndFinishThroughEndOfInput(); try await consume.value
  let done = Date().timeIntervalSince(end)
  let rows = log.rows
  let lastFinal = rows.last(where:{$0.2})
  let first = rows.first(where:{!$0.1.isEmpty})
  let final = rows.filter{$0.2}.map{$0.1}.joined()
  func norm(_ s:String)->String{ s.lowercased().filter{$0.isLetter||$0.isNumber||$0==" "}.trimmingCharacters(in:.whitespaces) }
  let same = rows.first(where:{ norm($0.1) == norm(final) })
  print(String(format:"%@ %@ dur=%.2f prep=%.0fms partials=%d firstText@%.2fs textEqualsFinal=%+.0fms finalAfterEnd=%.0fms done=%.0fms mem=%.0fMB | %@", mode, (path as NSString).lastPathComponent, dur, prep*1000, rows.filter{!$0.2}.count, first.map{$0.0.timeIntervalSince(start)} ?? -1, (same.map{$0.0.timeIntervalSince(end)} ?? 99)*1000, (lastFinal.map{$0.0.timeIntervalSince(end)} ?? 99)*1000, done*1000, rss(), final))
  if ProcessInfo.processInfo.environment["V"] != nil { for r in rows { print(String(format:"   %.2fs %@ %@", r.0.timeIntervalSince(start), r.2 ? "FINAL":"part", r.1)) } }
}
for p in files { try await run(p) }
