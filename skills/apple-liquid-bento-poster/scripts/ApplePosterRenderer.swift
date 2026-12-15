import SwiftUI
import AppKit
import CoreImage
import CoreImage.CIFilterBuiltins
import UniformTypeIdentifiers

// MARK: - JSON Schema

struct DeckConfig: Codable {
    let footerBrand: String
    let slides: [SlideConfig]
}

struct SlideConfig: Codable {
    let kind: String // "cover" | "product" | "closing"
    let tag: String
    let symbol: String?
    let title: String
    let titleAccent: String?
    let subtitle: String
    let whatLabel: String?
    let what: String?
    let whyLabel: String?
    let why: String?
    let howLabel: String?
    let how: String?
    let impactLabel: String?
    let impact: String?
    let rows: [IndexRow]?
    let cta: String
}

struct IndexRow: Codable {
    let num: String
    let name: String
    let desc: String
}

// MARK: - Rich Text Parser (**bold** and ==highlight==)

enum TextRun {
    case plain(String)
    case bold(String)
    case mark(String, bold: Bool)
}

func parseRichRuns(_ input: String) -> [TextRun] {
    var runs: [TextRun] = []
    let pattern = #"(==.*?==|\*\*.*?\*\*)"#
    let regex = try! NSRegularExpression(pattern: pattern)
    let ns = input as NSString
    var last = 0
    for match in regex.matches(in: input, range: NSRange(location: 0, length: ns.length)) {
        if match.range.location > last {
            runs.append(.plain(ns.substring(with: NSRange(location: last, length: match.range.location - last))))
        }
        let token = ns.substring(with: match.range)
        if token.hasPrefix("==") && token.hasSuffix("==") {
            let inner = String(token.dropFirst(2).dropLast(2))
            if inner.hasPrefix("**") && inner.hasSuffix("**") {
                runs.append(.mark(String(inner.dropFirst(2).dropLast(2)), bold: true))
            } else {
                runs.append(.mark(inner, bold: false))
            }
        } else if token.hasPrefix("**") && token.hasSuffix("**") {
            let inner = String(token.dropFirst(2).dropLast(2))
            if inner.hasPrefix("==") && inner.hasSuffix("==") {
                runs.append(.mark(String(inner.dropFirst(2).dropLast(2)), bold: true))
            } else {
                runs.append(.bold(inner))
            }
        }
        last = match.range.location + match.range.length
    }
    if last < ns.length {
        runs.append(.plain(ns.substring(from: last)))
    }
    return runs
}

func makeRichAttributedString(
    _ text: String,
    size: CGFloat,
    baseWeight: Font.Weight = .regular,
    color: Color,
    highlightColor: Color
) -> AttributedString {
    var result = AttributedString()
    for run in parseRichRuns(text) {
        switch run {
        case .plain(let s):
            var a = AttributedString(s)
            a.font = .system(size: size, weight: baseWeight)
            a.foregroundColor = color
            result += a
        case .bold(let s):
            var a = AttributedString(s)
            a.font = .system(size: size, weight: .bold)
            a.foregroundColor = color
            result += a
        case .mark(let s, let isBold):
            var a = AttributedString(s)
            a.font = .system(size: size, weight: isBold ? .bold : .semibold)
            a.foregroundColor = color
            a.backgroundColor = highlightColor
            result += a
        }
    }
    return result
}

// MARK: - Native SwiftUI Views

struct MeshBackdropView: View {
    let variant: Int

    var body: some View {
        let p = Float(variant) * 0.12
        let midX = min(0.75, max(0.30, 0.56 + 0.14 * sin(p * 3.0)))
        let midY = min(0.68, max(0.42, 0.54 + 0.10 * cos(p * 2.5)))
        MeshGradient(
            width: 3, height: 3,
            points: [
                [0.0, 0.0], [0.5, 0.0], [1.0, 0.0],
                [0.0, 0.45], [midX, midY], [1.0, 0.48],
                [0.0, 1.0], [0.5, 1.0], [1.0, 1.0]
            ],
            colors: [
                Color(red: 0.96, green: 0.97, blue: 0.99),
                Color(red: 0.95, green: 0.97, blue: 0.995),
                Color(red: 0.91, green: 0.95, blue: 1.0),

                Color(red: 0.88, green: 0.94, blue: 1.0),
                Color(red: 0.56, green: 0.80, blue: 1.0),
                Color(red: 0.22, green: 0.60, blue: 0.98),

                Color(red: 0.72, green: 0.86, blue: 1.0),
                Color(red: 0.30, green: 0.65, blue: 0.99),
                Color(red: 0.04, green: 0.46, blue: 0.90)
            ]
        )
    }
}

struct LiquidGlassCard<Content: View>: View {
    let radius: CGFloat
    let tint: Color
    @ViewBuilder let content: Content

    init(radius: CGFloat = 24, tint: Color = Color.white.opacity(0.76), @ViewBuilder content: () -> Content) {
        self.radius = radius
        self.tint = tint
        self.content = content()
    }

    var body: some View {
        content
            .frame(maxWidth: .infinity, alignment: .leading)
            .background(
                ZStack {
                    RoundedRectangle(cornerRadius: radius, style: .continuous)
                        .fill(tint)
                    RoundedRectangle(cornerRadius: radius, style: .continuous)
                        .fill(
                            LinearGradient(
                                colors: [Color.white.opacity(0.38), Color.white.opacity(0.0)],
                                startPoint: .top,
                                endPoint: .center
                            )
                        )
                    RoundedRectangle(cornerRadius: radius, style: .continuous)
                        .strokeBorder(
                            LinearGradient(
                                colors: [Color.white.opacity(0.85), Color.white.opacity(0.22)],
                                startPoint: .topLeading,
                                endPoint: .bottomTrailing
                            ),
                            lineWidth: 1.25
                        )
                }
            )
            .shadow(color: Color(red: 0.03, green: 0.12, blue: 0.28).opacity(0.07), radius: 16, x: 0, y: 8)
    }
}

struct AppleBlueSurface<Content: View>: View {
    let radius: CGFloat
    @ViewBuilder let content: Content

    init(radius: CGFloat = 26, @ViewBuilder content: () -> Content) {
        self.radius = radius
        self.content = content()
    }

    var body: some View {
        content
            .frame(maxWidth: .infinity, alignment: .leading)
            .background(
                ZStack {
                    RoundedRectangle(cornerRadius: radius, style: .continuous)
                        .fill(
                            LinearGradient(
                                stops: [
                                    .init(color: Color(red: 0.039, green: 0.518, blue: 1.0), location: 0.0),
                                    .init(color: Color(red: 0.0, green: 0.443, blue: 0.890), location: 0.52),
                                    .init(color: Color(red: 0.0, green: 0.302, blue: 0.680), location: 1.0)
                                ],
                                startPoint: .topLeading,
                                endPoint: .bottomTrailing
                            )
                        )
                    RoundedRectangle(cornerRadius: radius, style: .continuous)
                        .fill(
                            LinearGradient(
                                colors: [Color.white.opacity(0.16), Color.clear],
                                startPoint: .top,
                                endPoint: .center
                            )
                        )
                    RoundedRectangle(cornerRadius: radius, style: .continuous)
                        .strokeBorder(
                            LinearGradient(
                                colors: [Color.white.opacity(0.55), Color.white.opacity(0.14)],
                                startPoint: .topLeading,
                                endPoint: .bottomTrailing
                            ),
                            lineWidth: 1.25
                        )
                }
            )
            .shadow(color: Color(red: 0.0, green: 0.15, blue: 0.38).opacity(0.16), radius: 18, x: 0, y: 10)
    }
}

struct GlassCapsule: View {
    let text: String
    var symbol: String? = nil
    var isBlue: Bool = false

    var body: some View {
        HStack(spacing: 8) {
            if let symbol {
                Image(systemName: symbol)
                    .font(.system(size: 14, weight: .semibold))
            }
            Text(text)
                .font(.system(size: 14, weight: .semibold))
                .tracking(0.5)
        }
        .foregroundColor(isBlue ? .white : Color(red: 0.34, green: 0.36, blue: 0.41))
        .padding(.horizontal, 20)
        .padding(.vertical, 10)
        .background(
            Group {
                if isBlue {
                    Capsule()
                        .fill(
                            LinearGradient(
                                colors: [Color(red: 0.039, green: 0.518, blue: 1.0), Color(red: 0.0, green: 0.443, blue: 0.890)],
                                startPoint: .topLeading,
                                endPoint: .bottomTrailing
                            )
                        )
                        .overlay(Capsule().strokeBorder(Color.white.opacity(0.42), lineWidth: 1.0))
                } else {
                    Capsule()
                        .fill(Color.white.opacity(0.82))
                        .overlay(Capsule().strokeBorder(Color.white.opacity(0.9), lineWidth: 1.0))
                }
            }
        )
        .shadow(color: Color.black.opacity(isBlue ? 0.14 : 0.05), radius: 10, x: 0, y: 4)
    }
}

struct SlideFooter: View {
    let brand: String
    let idx: Int
    let total: Int

    var body: some View {
        VStack(spacing: 14) {
            Rectangle()
                .fill(Color.white.opacity(0.26))
                .frame(height: 1)
            HStack {
                Text(brand)
                    .font(.system(size: 13.5, weight: .semibold))
                    .tracking(0.6)
                    .foregroundColor(Color(red: 0.14, green: 0.18, blue: 0.25).opacity(0.72))
                Spacer()
                Text(String(format: "%02d / %02d", idx, total))
                    .font(.system(size: 13.5, weight: .bold))
                    .foregroundColor(.white.opacity(0.92))
            }
        }
    }
}

struct ProductPosterView: View {
    let slide: SlideConfig
    let idx: Int
    let total: Int
    let footerBrand: String

    let inkPrimary = Color(red: 0.086, green: 0.094, blue: 0.114)
    let inkSecondary = Color(red: 0.36, green: 0.39, blue: 0.44)
    let blueAccent = Color(red: 0.0, green: 0.40, blue: 0.84)

    var body: some View {
        ZStack {
            MeshBackdropView(variant: idx)

            VStack(alignment: .leading, spacing: 0) {
                GlassCapsule(text: slide.tag, symbol: slide.symbol, isBlue: false)
                    .padding(.bottom, 22)

                Text(slide.title)
                    .font(.system(size: 64, weight: .bold))
                    .tracking(-1.8)
                    .foregroundColor(inkPrimary)
                    .padding(.bottom, 8)

                Text(slide.subtitle)
                    .font(.system(size: 25, weight: .regular))
                    .tracking(-0.2)
                    .foregroundColor(inkSecondary)
                    .lineSpacing(4)
                    .fixedSize(horizontal: false, vertical: true)

                Spacer(minLength: 24)

                VStack(spacing: 20) {
                    // Tier 3: Compact 2-Column Context Bento
                    HStack(alignment: .top, spacing: 20) {
                        LiquidGlassCard(radius: 24, tint: Color(red: 0.93, green: 0.97, blue: 1.0).opacity(0.80)) {
                            VStack(alignment: .leading, spacing: 10) {
                                Text(slide.whatLabel ?? "WHAT IT DOES")
                                    .font(.system(size: 13, weight: .bold))
                                    .tracking(0.8)
                                    .foregroundColor(blueAccent)
                                Text(makeRichAttributedString(
                                    slide.what ?? "",
                                    size: 21,
                                    baseWeight: .regular,
                                    color: inkPrimary,
                                    highlightColor: Color(red: 0.04, green: 0.52, blue: 1.0).opacity(0.15)
                                ))
                                .lineSpacing(4)
                                .fixedSize(horizontal: false, vertical: true)
                            }
                            .padding(24)
                        }

                        LiquidGlassCard(radius: 24, tint: Color.white.opacity(0.76)) {
                            VStack(alignment: .leading, spacing: 10) {
                                Text(slide.whyLabel ?? "WHY IT MATTERS")
                                    .font(.system(size: 13, weight: .bold))
                                    .tracking(0.8)
                                    .foregroundColor(inkSecondary)
                                Text(makeRichAttributedString(
                                    slide.why ?? "",
                                    size: 21,
                                    baseWeight: .regular,
                                    color: inkPrimary,
                                    highlightColor: Color(red: 1.0, green: 0.85, blue: 0.16).opacity(0.32)
                                ))
                                .lineSpacing(4)
                                .fixedSize(horizontal: false, vertical: true)
                            }
                            .padding(24)
                        }
                    }

                    // Tier 2: Institutional Workflow
                    LiquidGlassCard(radius: 26, tint: Color.white.opacity(0.80)) {
                        VStack(alignment: .leading, spacing: 10) {
                            Text(slide.howLabel ?? "HOW GOVERNMENTS USE IT")
                                .font(.system(size: 13.5, weight: .bold))
                                .tracking(0.8)
                                .foregroundColor(blueAccent)
                            Text(makeRichAttributedString(
                                slide.how ?? "",
                                size: 24,
                                baseWeight: .regular,
                                color: inkPrimary,
                                highlightColor: Color(red: 0.04, green: 0.52, blue: 1.0).opacity(0.14)
                            ))
                            .lineSpacing(5)
                            .fixedSize(horizontal: false, vertical: true)
                        }
                        .padding(26)
                    }

                    // Tier 1: Hero Impact (Apple System Blue)
                    AppleBlueSurface(radius: 28) {
                        VStack(alignment: .leading, spacing: 14) {
                            Text(slide.impactLabel ?? "PUBLIC MONEY SAVED")
                                .font(.system(size: 14.5, weight: .bold))
                                .tracking(0.9)
                                .foregroundColor(Color.white.opacity(0.90))
                            Rectangle()
                                .fill(Color.white.opacity(0.20))
                                .frame(height: 1)
                            Text(makeRichAttributedString(
                                slide.impact ?? "",
                                size: 27.5,
                                baseWeight: .medium,
                                color: .white,
                                highlightColor: Color.white.opacity(0.22)
                            ))
                            .lineSpacing(6)
                            .fixedSize(horizontal: false, vertical: true)
                        }
                        .padding(28)
                    }
                }

                Spacer(minLength: 24)

                GlassCapsule(text: slide.cta, symbol: "arrow.up.right", isBlue: true)
                    .padding(.bottom, 26)

                SlideFooter(brand: footerBrand, idx: idx, total: total)
            }
            .padding(.horizontal, 60)
            .padding(.top, 62)
            .padding(.bottom, 48)
        }
        .frame(width: 1080, height: 1350)
    }
}

struct CoverPosterView: View {
    let slide: SlideConfig
    let idx: Int
    let total: Int
    let footerBrand: String

    let inkPrimary = Color(red: 0.086, green: 0.094, blue: 0.114)
    let inkSecondary = Color(red: 0.36, green: 0.39, blue: 0.44)
    let blueAccent = Color(red: 0.039, green: 0.518, blue: 1.0)

    var body: some View {
        ZStack {
            MeshBackdropView(variant: 0)

            VStack(alignment: .leading, spacing: 0) {
                GlassCapsule(text: slide.tag, symbol: slide.symbol, isBlue: false)
                    .padding(.bottom, 24)

                Text(slide.title)
                    .font(.system(size: 62, weight: .bold))
                    .tracking(-1.8)
                    .foregroundColor(inkPrimary)
                if let accent = slide.titleAccent {
                    Text(accent)
                        .font(.system(size: 62, weight: .bold))
                        .tracking(-1.8)
                        .foregroundColor(blueAccent)
                        .padding(.bottom, 12)
                }

                Text(slide.subtitle)
                    .font(.system(size: 23, weight: .regular))
                    .foregroundColor(inkSecondary)
                    .lineSpacing(4)
                    .fixedSize(horizontal: false, vertical: true)

                Spacer(minLength: 22)

                HStack(alignment: .top, spacing: 20) {
                    LiquidGlassCard(radius: 22, tint: Color.white.opacity(0.80)) {
                        VStack(alignment: .leading, spacing: 8) {
                            Text(slide.whatLabel ?? "THE PROBLEM")
                                .font(.system(size: 13, weight: .bold))
                                .tracking(0.8)
                                .foregroundColor(Color(red: 0.77, green: 0.22, blue: 0.17))
                            Text(slide.what ?? "")
                                .font(.system(size: 20, weight: .medium))
                                .foregroundColor(inkPrimary)
                                .lineSpacing(4)
                        }
                        .padding(22)
                    }
                    LiquidGlassCard(radius: 22, tint: Color.white.opacity(0.80)) {
                        VStack(alignment: .leading, spacing: 8) {
                            Text(slide.whyLabel ?? "THE STANDARD")
                                .font(.system(size: 13, weight: .bold))
                                .tracking(0.8)
                                .foregroundColor(Color(red: 0.0, green: 0.40, blue: 0.84))
                            Text(slide.why ?? "")
                                .font(.system(size: 20, weight: .medium))
                                .foregroundColor(inkPrimary)
                                .lineSpacing(4)
                        }
                        .padding(22)
                    }
                }
                .padding(.bottom, 20)

                AppleBlueSurface(radius: 26) {
                    VStack(alignment: .leading, spacing: 14) {
                        Text(slide.impactLabel ?? "6-PRODUCT BREAKDOWN")
                            .font(.system(size: 13.5, weight: .bold))
                            .tracking(0.9)
                            .foregroundColor(Color.white.opacity(0.86))
                        Rectangle().fill(Color.white.opacity(0.20)).frame(height: 1)
                        VStack(spacing: 14) {
                            ForEach(Array((slide.rows ?? []).enumerated()), id: \.offset) { i, row in
                                HStack {
                                    Text(row.num)
                                        .font(.system(size: 16, weight: .semibold))
                                        .foregroundColor(Color.white.opacity(0.78))
                                        .frame(width: 34, alignment: .leading)
                                    Text(row.name)
                                        .font(.system(size: 21, weight: .semibold))
                                        .foregroundColor(.white)
                                    Spacer()
                                    Text(row.desc)
                                        .font(.system(size: 18, weight: .regular))
                                        .foregroundColor(Color.white.opacity(0.90))
                                }
                                if i < (slide.rows?.count ?? 0) - 1 {
                                    Rectangle().fill(Color.white.opacity(0.14)).frame(height: 1)
                                }
                            }
                        }
                    }
                    .padding(26)
                }

                Spacer(minLength: 22)

                GlassCapsule(text: slide.cta, symbol: "hand.point.right.fill", isBlue: false)
                    .padding(.bottom, 26)

                SlideFooter(brand: footerBrand, idx: idx, total: total)
            }
            .padding(.horizontal, 60)
            .padding(.top, 62)
            .padding(.bottom, 48)
        }
        .frame(width: 1080, height: 1350)
    }
}

struct ClosingPosterView: View {
    let slide: SlideConfig
    let idx: Int
    let total: Int
    let footerBrand: String

    let inkPrimary = Color(red: 0.086, green: 0.094, blue: 0.114)
    let blueAccent = Color(red: 0.039, green: 0.518, blue: 1.0)

    var body: some View {
        ZStack {
            MeshBackdropView(variant: idx)

            VStack(alignment: .leading, spacing: 0) {
                GlassCapsule(text: slide.tag, symbol: slide.symbol, isBlue: false)
                    .padding(.bottom, 24)

                Text(slide.title)
                    .font(.system(size: 62, weight: .bold))
                    .tracking(-1.8)
                    .foregroundColor(inkPrimary)
                if let accent = slide.titleAccent {
                    Text(accent)
                        .font(.system(size: 62, weight: .bold))
                        .tracking(-1.8)
                        .foregroundColor(blueAccent)
                }

                Spacer(minLength: 24)

                VStack(spacing: 20) {
                    LiquidGlassCard(radius: 24, tint: Color.white.opacity(0.80)) {
                        VStack(alignment: .leading, spacing: 10) {
                            Text(slide.whatLabel ?? "01  ·  OPEN CODE")
                                .font(.system(size: 13.5, weight: .bold))
                                .tracking(0.8)
                                .foregroundColor(Color(red: 0.0, green: 0.40, blue: 0.84))
                            Text(makeRichAttributedString(slide.what ?? "", size: 22, color: inkPrimary, highlightColor: Color(red: 0.04, green: 0.52, blue: 1.0).opacity(0.14)))
                                .lineSpacing(5)
                        }
                        .padding(26)
                    }

                    LiquidGlassCard(radius: 24, tint: Color.white.opacity(0.80)) {
                        VStack(alignment: .leading, spacing: 10) {
                            Text(slide.whyLabel ?? "02  ·  VERIFIED TESTS")
                                .font(.system(size: 13.5, weight: .bold))
                                .tracking(0.8)
                                .foregroundColor(Color(red: 0.0, green: 0.40, blue: 0.84))
                            Text(makeRichAttributedString(slide.why ?? "", size: 22, color: inkPrimary, highlightColor: Color(red: 1.0, green: 0.85, blue: 0.16).opacity(0.32)))
                                .lineSpacing(5)
                        }
                        .padding(26)
                    }

                    AppleBlueSurface(radius: 28) {
                        VStack(alignment: .leading, spacing: 14) {
                            Text(slide.impactLabel ?? "DEPLOY WITH VALREND")
                                .font(.system(size: 14.5, weight: .bold))
                                .tracking(0.9)
                                .foregroundColor(Color.white.opacity(0.90))
                            Rectangle().fill(Color.white.opacity(0.20)).frame(height: 1)
                            Text(makeRichAttributedString(slide.impact ?? "", size: 26, baseWeight: .medium, color: .white, highlightColor: Color.white.opacity(0.22)))
                                .lineSpacing(6)
                        }
                        .padding(28)
                    }
                }

                Spacer(minLength: 24)

                GlassCapsule(text: slide.cta, symbol: "globe", isBlue: false)
                    .padding(.bottom, 26)

                SlideFooter(brand: footerBrand, idx: idx, total: total)
            }
            .padding(.horizontal, 60)
            .padding(.top, 62)
            .padding(.bottom, 48)
        }
        .frame(width: 1080, height: 1350)
    }
}

// MARK: - CLI Entrypoint

@MainActor
func runCLI() {
    let args = CommandLine.arguments
    guard let cfgIdx = args.firstIndex(of: "--config"), cfgIdx + 1 < args.count,
          let outIdx = args.firstIndex(of: "--out"), outIdx + 1 < args.count else {
        print("Usage: ApplePosterRenderer --config <deck.json> --out <dir>")
        exit(1)
    }
    let configPath = args[cfgIdx + 1]
    let outDir = args[outIdx + 1]

    let _ = NSApplication.shared
    let fm = FileManager.default
    try? fm.createDirectory(atPath: outDir, withIntermediateDirectories: true)

    let data = try! Data(contentsOf: URL(fileURLWithPath: configPath))
    let deck = try! JSONDecoder().decode(DeckConfig.self, from: data)
    let total = deck.slides.count

    for (i, slide) in deck.slides.enumerated() {
        let idx = i + 1
        let view: AnyView
        switch slide.kind {
        case "cover":
            view = AnyView(CoverPosterView(slide: slide, idx: idx, total: total, footerBrand: deck.footerBrand))
        case "closing":
            view = AnyView(ClosingPosterView(slide: slide, idx: idx, total: total, footerBrand: deck.footerBrand))
        default:
            view = AnyView(ProductPosterView(slide: slide, idx: idx, total: total, footerBrand: deck.footerBrand))
        }
        let renderer = ImageRenderer(content: view)
        renderer.scale = 2.0 // 2160 x 2700
        guard let cgImg = renderer.cgImage else {
            fputs("Failed to render slide \(idx)\n", stderr)
            exit(1)
        }
        let rep = NSBitmapImageRep(cgImage: cgImg)
        guard let jpg = rep.representation(using: .jpeg, properties: [.compressionFactor: 1.0]) else {
            exit(1)
        }
        let outFile = "\(outDir)/slide_\(idx).jpg"
        try! jpg.write(to: URL(fileURLWithPath: outFile))
        print("Saved \(outFile) (\(cgImg.width)x\(cgImg.height))")
    }
}

MainActor.assumeIsolated {
    runCLI()
}
