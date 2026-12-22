// サイトのキーボードの絵の座標を、アプリの配置のコード（DuoKeyboard の DuoKeyboardCore）から書き出す。
// アプリの並びを変えたら、DuoKeyboardCore/*.swift と一緒にビルドして走らせ、出力を tools/boards.json に置く（README）。
// 出すのは 1 つの面につきキーの配列: [x, y, 幅, 高さ, 字, 種類, 払う字, 機能キーの字の大きさ（ほかは 0）]。幅 801・高さ 232 の座標。
import CoreGraphics
import Foundation

@main
struct DumpBoards {
    static func keys(_ language: Language, right: Pattern, left: Pattern = .flick, mirrored: Bool = false) -> [[Any]] {
        let size = CGSize(width: 801, height: 232)
        var input = LayoutInput(size: size, widthClass: FormSelector.widthClass(width: size.width, thresholds: .provisional),
                                language: language, pattern: right)
        input.needsSwitchKey = true
        input.leftPattern = left
        input.mirrored = mirrored
        func tenth(_ value: CGFloat) -> Double { (Double(value) * 10).rounded() / 10 }
        return BoardLayoutBuilder.build(input).keys.map { placement in
            let style: String
            switch placement.key.style {
            case .character: style = "c"
            case .function: style = "f"
            case .candidate: style = "p"
            }
            let f = placement.frame
            let size = placement.key.style == .function ? Double(Key.functionLabelSize(placement.key.label)) : 0
            return [tenth(f.minX), tenth(f.minY), tenth(f.width), tenth(f.height), placement.key.label, style, placement.key.hints.joined(), size]
        }
    }

    static func main() throws {
        let boards: [String: [[Any]]] = [
            "ja-flick": keys(.japanese, right: .flick),
            "ja-qwerty": keys(.japanese, right: .qwerty),
            "ja-qwerty-mirror": keys(.japanese, right: .qwerty, mirrored: true),
            "en-flick": keys(.english, right: .flick),
            "en-qwerty": keys(.english, right: .qwerty),
            "en-qwerty-mirror": keys(.english, right: .qwerty, mirrored: true),
            "en-split": keys(.english, right: .qwerty, left: .qwerty),
        ]
        let data = try JSONSerialization.data(withJSONObject: boards, options: [.sortedKeys, .withoutEscapingSlashes])
        FileHandle.standardOutput.write(data)
    }
}
