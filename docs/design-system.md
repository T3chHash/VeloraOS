# Velora 0.1.0 Design System

## 1. Visual Philosophy
Velora pairs a calm, architectural macOS-inspired spatial hierarchy with KDE Plasma 6.6 native rendering. Surfaces are crisp, corners are consistently rounded, translucency is restrained (`0.78–0.86` alpha with subtle blur), and motion is purposeful.

## 2. Color Tokens

### Light Theme (`VeloraLight`)
| Token | Hex | Usage |
|---|---|---|
| `bg.canvas` | `#F4F5F8` | Base desktop & window background |
| `bg.surface` | `#FFFFFF` | Elevated cards, popovers, active views |
| `bg.panel` | `#ECEEF3` (`alpha 0.82`) | Top panel & floating dock |
| `bg.subtle` | `#E4E7EE` | Recessed inputs, inactive tabs |
| `fg.primary` | `#16181D` | Primary text & icons |
| `fg.secondary` | `#525866` | Subtitles, metadata, inactive icons |
| `fg.disabled` | `#9CA3AF` | Disabled controls |
| `border.hairline` | `#D8DCE5` | 1px subtle dividers & window outlines |
| `accent.primary` | `#2F6FED` | Primary brand accent (Velora Cobalt) |
| `accent.hover` | `#255CD0` | Hover state |
| `accent.pressed` | `#1D4BB0` | Pressed state |
| `traffic.close` | `#FF5F57` | Close button (Red) |
| `traffic.minimize` | `#FEBC2E` | Minimize button (Yellow) |
| `traffic.maximize` | `#28C840` | Maximize/Restore button (Green) |
| `traffic.inactive` | `#C7CBD4` | Inactive window traffic-light fill |

### Dark Theme (`VeloraDark`)
| Token | Hex | Usage |
|---|---|---|
| `bg.canvas` | `#12141A` | Base desktop & window background |
| `bg.surface` | `#1B1E27` | Elevated cards, popovers, active views |
| `bg.panel` | `#161922` (`alpha 0.80`) | Top panel & floating dock |
| `bg.subtle` | `#232734` | Recessed inputs, inactive tabs |
| `fg.primary` | `#F3F4F8` | Primary text & icons |
| `fg.secondary` | `#9BA3B4` | Subtitles, metadata, inactive icons |
| `fg.disabled` | `#5C6373` | Disabled controls |
| `border.hairline` | `#2B3040` | 1px subtle dividers & window outlines |
| `accent.primary` | `#4C8DFF` | Primary brand accent (Velora Cobalt Dark) |
| `accent.hover` | `#639CFF` | Hover state |
| `accent.pressed` | `#3B79E6` | Pressed state |
| `traffic.close` | `#FF5F57` | Close button (Red) |
| `traffic.minimize` | `#FEBC2E` | Minimize button (Yellow) |
| `traffic.maximize` | `#28C840` | Maximize/Restore button (Green) |
| `traffic.inactive` | `#434957` | Inactive window traffic-light fill |

## 3. Typography (English & Persian)
- **UI Sans:** `Inter` (English/Latin) paired with `Vazirmatn` (Persian/Arabic) via Fontconfig fallback chain (`fonts-inter`, `fonts-vazirmatn`).
- **Monospace:** `JetBrains Mono` (`fonts-jetbrains-mono`), fallback `DejaVu Sans Mono`.
- **Scale:**
  - Display: `24pt` / `600`
  - Title: `15pt` / `600`
  - Body: `10.5pt` / `400`
  - Caption / Panel: `9.5pt` / `500`
  - Small / Badge: `8.5pt` / `500`

## 4. Spacing, Radii, and Shadows
- **Base Grid:** `4px` (`4, 8, 12, 16, 20, 24, 32`)
- **Corner Radii:**
  - Windows & Large Popovers: `12px`
  - Floating Dock: `18px`
  - Cards & Dialogs: `10px`
  - Buttons & Inputs: `8px`
  - Traffic-Light Buttons: `100%` (12px diameter circle, 20px hit target)
- **Shadows:** Soft ambient elevation (`0 12px 32px rgba(0,0,0,0.22)` dark, `0 10px 28px rgba(15,23,42,0.12)` light).

## 5. Motion & Presets
- **Standard Motion:** `180ms` (`OutCubic`) for window open/close/minimize, `140ms` for popovers and dock hover, `220ms` for overview/workspace transitions.
- **Reduced Motion:** `AnimationDurationFactor=0` (or `0.15` for essential fades), disables zoom/magic-lamp/wobbly transitions.
- **Lightweight Preset:** Disables KWin blur/translucency and reduces shadows for low-power or compatibility use.
