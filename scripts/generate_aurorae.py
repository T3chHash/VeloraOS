#!/usr/bin/env python3
"""Generate Velora Light and Dark Aurorae window decorations with macOS-style traffic lights."""

from pathlib import Path

ROOT = Path(r"I:\veloraos\themes\aurorae")

THEMES = {
    "Velora-Light": {
        "name": "Velora Light",
        "comment": "Velora macOS-inspired light window decoration with traffic-light controls",
        "bg": "#F4F5F8",
        "bg_inactive": "#ECEEF3",
        "border": "#D5DAE3",
        "text": "#16181D",
        "text_inactive": "#6B7280",
        "inactive_btn": "#C7CBD4",
    },
    "Velora-Dark": {
        "name": "Velora Dark",
        "comment": "Velora macOS-inspired dark window decoration with traffic-light controls",
        "bg": "#1B1E27",
        "bg_inactive": "#151821",
        "border": "#2E3444",
        "text": "#F3F4F8",
        "text_inactive": "#7B8498",
        "inactive_btn": "#434957",
    },
}


def decoration_svg(bg: str, bg_inactive: str, border: str) -> str:
    # Includes hint-stretch-borders so KSvg.FrameSvgItem stretches borders cleanly without tiling ticks
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
  <rect id="hint-stretch-borders" x="0" y="0" width="1" height="1" fill="none"/>
  <g id="decoration-center">
    <rect x="20" y="40" width="40" height="40" fill="{bg}"/>
  </g>
  <g id="decoration-topleft">
    <path d="M20 40 L20 20 L12 20 Q0 20 0 32 L0 40 Z" fill="{bg}"/>
    <path d="M0.5 40 L0.5 32 Q0.5 20.5 12 20.5 L20 20.5" fill="none" stroke="{border}" stroke-width="1"/>
  </g>
  <g id="decoration-top">
    <rect x="20" y="20" width="40" height="20" fill="{bg}"/>
    <rect x="20" y="20" width="40" height="1" fill="{border}"/>
  </g>
  <g id="decoration-topright">
    <path d="M60 40 L60 20 L68 20 Q80 20 80 32 L80 40 Z" fill="{bg}"/>
    <path d="M60 20.5 L68 20.5 Q79.5 20.5 79.5 32 L79.5 40" fill="none" stroke="{border}" stroke-width="1"/>
  </g>
  <g id="decoration-left">
    <rect x="0" y="40" width="20" height="40" fill="{bg}"/>
    <rect x="0" y="40" width="1" height="40" fill="{border}"/>
  </g>
  <g id="decoration-right">
    <rect x="60" y="40" width="20" height="40" fill="{bg}"/>
    <rect x="79" y="40" width="1" height="40" fill="{border}"/>
  </g>
  <g id="decoration-bottomleft">
    <rect x="0" y="80" width="20" height="20" fill="{bg}"/>
    <path d="M0.5 80 L0.5 99.5 L20 99.5" fill="none" stroke="{border}" stroke-width="1"/>
  </g>
  <g id="decoration-bottom">
    <rect x="20" y="80" width="40" height="20" fill="{bg}"/>
    <rect x="20" y="99" width="40" height="1" fill="{border}"/>
  </g>
  <g id="decoration-bottomright">
    <rect x="60" y="80" width="20" height="20" fill="{bg}"/>
    <path d="M60 99.5 L79.5 99.5 L79.5 80" fill="none" stroke="{border}" stroke-width="1"/>
  </g>

  <g id="decoration-inactive-center">
    <rect x="100" y="40" width="40" height="40" fill="{bg_inactive}"/>
  </g>
  <g id="decoration-inactive-topleft">
    <path d="M100 40 L100 20 L92 20 Q80 20 80 32 L80 40 Z" fill="{bg_inactive}"/>
    <path d="M80.5 40 L80.5 32 Q80.5 20.5 92 20.5 L100 20.5" fill="none" stroke="{border}" stroke-width="1"/>
  </g>
  <g id="decoration-inactive-top">
    <rect x="100" y="20" width="40" height="20" fill="{bg_inactive}"/>
    <rect x="100" y="20" width="40" height="1" fill="{border}"/>
  </g>
  <g id="decoration-inactive-topright">
    <path d="M140 40 L140 20 L148 20 Q160 20 160 32 L160 40 Z" fill="{bg_inactive}"/>
    <path d="M140 20.5 L148 20.5 Q159.5 20.5 159.5 32 L159.5 40" fill="none" stroke="{border}" stroke-width="1"/>
  </g>
  <g id="decoration-inactive-left">
    <rect x="80" y="40" width="20" height="40" fill="{bg_inactive}"/>
    <rect x="80" y="40" width="1" height="40" fill="{border}"/>
  </g>
  <g id="decoration-inactive-right">
    <rect x="140" y="40" width="20" height="40" fill="{bg_inactive}"/>
    <rect x="159" y="40" width="1" height="40" fill="{border}"/>
  </g>
  <g id="decoration-inactive-bottomleft">
    <rect x="80" y="80" width="20" height="20" fill="{bg_inactive}"/>
    <path d="M80.5 80 L80.5 99.5 L100 99.5" fill="none" stroke="{border}" stroke-width="1"/>
  </g>
  <g id="decoration-inactive-bottom">
    <rect x="100" y="80" width="40" height="20" fill="{bg_inactive}"/>
    <rect x="100" y="99" width="40" height="1" fill="{border}"/>
  </g>
  <g id="decoration-inactive-bottomright">
    <rect x="140" y="80" width="20" height="20" fill="{bg_inactive}"/>
    <path d="M140 99.5 L159.5 99.5 L159.5 80" fill="none" stroke="{border}" stroke-width="1"/>
  </g>
</svg>
"""


def main() -> None:
    for slug, cfg in THEMES.items():
        tdir = ROOT / slug
        tdir.mkdir(parents=True, exist_ok=True)

        (tdir / "metadata.desktop").write_text(
            f"""[Desktop Entry]
Name={cfg['name']}
Comment={cfg['comment']}
Type=Service
X-KDE-ServiceTypes=KWin/Decoration
X-KDE-PluginInfo-Author=Velora OS Project
X-KDE-PluginInfo-Name={slug}
X-KDE-PluginInfo-Version=0.1.0
X-KDE-PluginInfo-License=GPL-3.0-or-later
""",
            encoding="utf-8",
        )

        (tdir / f"{slug}rc").write_text(
            f"""[General]
TitleAlignment=Center
TitleHeight=28
TitleEdgeTop=4
TitleEdgeBottom=4
TitleEdgeLeft=10
TitleEdgeRight=10
ButtonWidth=20
ButtonHeight=20
ButtonSpacing=6
ButtonMarginTop=4
ExplicitButtonSpacer=8
PaddingTop=0
PaddingBottom=0
PaddingLeft=0
PaddingRight=0
BorderTop=28
BorderBottom=1
BorderLeft=1
BorderRight=1
ActiveTextColor={cfg['text']}
InactiveTextColor={cfg['text_inactive']}
UseButtonShadow=false
""",
            encoding="utf-8",
        )

        (tdir / "decoration.svg").write_text(
            decoration_svg(cfg["bg"], cfg["bg_inactive"], cfg["border"]),
            encoding="utf-8",
        )

        def make_close(x_off: int) -> str:
            return f'    <path d="M{x_off+9} 9 L{x_off+15} 15 M{x_off+15} 9 L{x_off+9} 15" stroke="#4D0000" stroke-width="1.4" stroke-linecap="round"/>\n'

        def make_min(x_off: int) -> str:
            return f'    <path d="M{x_off+8.5} 12 L{x_off+15.5} 12" stroke="#704200" stroke-width="1.5" stroke-linecap="round"/>\n'

        def make_max(x_off: int) -> str:
            return (
                f'    <path d="M{x_off+9} 15 L{x_off+9} 9 L{x_off+15} 9 Z" fill="#004D0F"/>\n'
                f'    <path d="M{x_off+15} 9 L{x_off+15} 15 L{x_off+9} 15 Z" fill="#004D0F" opacity="0.75"/>\n'
            )

        def write_btn(filename: str, fill: str, hover: str, pressed: str, glyph_fn) -> None:
            # AuroraeButton.qml uses KSvg.FrameSvgItem with prefix: active, hover, pressed, inactive, deactivated
            # FrameSvg requires <prefix>-center element IDs!
            states = [
                (0, "active-center", fill, ""),
                (24, "hover-center", hover, glyph_fn(24)),
                (48, "pressed-center", pressed, glyph_fn(48)),
                (72, "inactive-center", cfg["inactive_btn"], ""),
                (96, "deactivated-center", cfg["inactive_btn"], ""),
            ]
            body = ['<svg xmlns="http://www.w3.org/2000/svg" width="120" height="24" viewBox="0 0 120 24">\n']
            for x_off, sid, color, glyph in states:
                cx = x_off + 12
                body.append(f'  <g id="{sid}">\n')
                body.append(f'    <rect x="{x_off}" y="0" width="24" height="24" fill="none"/>\n')
                body.append(
                    f'    <circle cx="{cx}" cy="12" r="6.5" fill="{color}" stroke="#000000" stroke-opacity="0.16" stroke-width="0.75"/>\n'
                )
                body.append(glyph)
                body.append("  </g>\n")
            body.append("</svg>\n")
            (tdir / filename).write_text("".join(body), encoding="utf-8")

        write_btn("close.svg", "#FF5F57", "#FF4B42", "#E0443E", make_close)
        write_btn("minimize.svg", "#FEBC2E", "#F5AE18", "#D99B16", make_min)
        write_btn("maximize.svg", "#28C840", "#1EB835", "#1AAB29", make_max)
        write_btn("restore.svg", "#28C840", "#1EB835", "#1AAB29", make_max)


if __name__ == "__main__":
    main()
    print("Generated Velora Aurorae themes (FrameSvg *-center + hint-stretch-borders).")
