import Foundation
import FoundationModels
typealias S = DynamicGenerationSchema
func str() -> S { S(type: String.self) }
func en(_ n:String,_ v:[String]) -> S { S(name:n, anyOf:v) }
func tool(_ n:String,_ d:String,_ p:[(String,S,Bool)]) -> S {
  S(name:n, description:d, properties:[S.Property(name:"tool", schema:en(n+"_name",[n]))] + p.map{ S.Property(name:$0.0, schema:$0.1, isOptional:$0.2) })
}
let defs:[(String,String,[(String,S,Bool)])] = [
 ("set_timer","Start a countdown timer for a number of minutes. Use for cooking, breaks, or 'tell me in X minutes'.",[("minutes",S(type:Double.self),false),("label",str(),true)]),
 ("set_alarm","Set a wake-up alarm at a clock time such as 7:00 or 18:30.",[("time",str(),false)]),
 ("create_reminder","Create a reminder to do something, optionally at a time or day.",[("text",str(),false),("when",str(),true)]),
 ("add_calendar_event","Add a meeting, appointment or event to the calendar.",[("title",str(),false),("when",str(),false)]),
 ("send_message","Send a text message to a person, telling them something.",[("contact",str(),false),("body",str(),false)]),
 ("call_contact","Phone a person.",[("contact",str(),false)]),
 ("open_app","Open or launch an application on the computer.",[("app",str(),false)]),
 ("set_volume","Change sound volume: louder, quieter, mute, or an exact level from 0 to 100.",[("direction",en("vd",["up","down","mute","set"]),false),("level",S(type:Int.self),true)]),
 ("set_brightness","Change screen brightness: brighter, dimmer, or an exact level from 0 to 100.",[("direction",en("bd",["up","down","set"]),false),("level",S(type:Int.self),true)]),
 ("control_music","Play, pause or skip music; query is a song, artist or genre.",[("action",en("ma",["play","pause","next","previous"]),false),("query",str(),true)]),
 ("get_weather","Get the weather forecast: rain, temperature, wind.",[("place",str(),true),("day",str(),true)]),
 ("toggle_setting","Turn Wi-Fi, Bluetooth, dark mode or do not disturb on or off.",[("setting",en("ts",["wifi","bluetooth","dark_mode","do_not_disturb"]),false),("on",S(type:Bool.self),false)]),
 ("create_note","Write down or save a note.",[("text",str(),false)]),
 ("lock_screen","Lock the computer.",[]),
 ("none","No tool fits the request.",[])]
@main struct M { static func main() async throws {
  let m = SystemLanguageModel.default
  guard case .available = m.availability else { print("UNAVAILABLE \(m.availability)"); return }
  let schema = try GenerationSchema(root:S(name:"Call", anyOf:defs.map{tool($0.0,$0.1,$0.2)}), dependencies:[])
  let ins = "You turn a spoken request into one tool call. Tools:\n" + defs.map{"- \($0.0): \($0.1)"}.joined(separator:"\n") + "\nIf no tool can do what was asked, choose none."
  let qs = try JSONDecoder().decode([String].self, from: Data(contentsOf: URL(fileURLWithPath:"phrases.json")))
  var out = ""; let t0 = Date()
  _ = try? await LanguageModelSession(instructions:ins).respond(to:"open Notes", schema:schema, options:GenerationOptions(sampling:.greedy))
  for q in qs {
    if Date().timeIntervalSince(t0) > 150 { print("STOPPED EARLY"); break }
    let s = LanguageModelSession(instructions:ins); let t = Date(); var o = ""
    do { o = try await s.respond(to:q, schema:schema, options:GenerationOptions(sampling:.greedy)).content.jsonString } catch { o = "ERR \(error)" }
    let d = try JSONSerialization.data(withJSONObject:["q":q,"ms":Date().timeIntervalSince(t)*1000,"out":String(o.prefix(400))]); out += String(data:d,encoding:.utf8)! + "\n"
  }
  try out.write(toFile:"apple.jsonl",atomically:true,encoding:.utf8); print("apple run done s",Int(Date().timeIntervalSince(t0)))
}}
