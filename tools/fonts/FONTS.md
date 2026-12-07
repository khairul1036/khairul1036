# Embedded fonts

Small Latin subsets, base64-embedded into each SVG so the design looks identical on every OS.
All fonts are licensed under the SIL Open Font License 1.1, which permits embedding and redistribution.

| File | Font | Source |
| --- | --- | --- |
| disp-300.woff2, disp-600.woff2 | Inter Display (Light, SemiBold) | rsms.me/inter |
| sans-400.woff2, sans-500.woff2 | Inter (Regular, Medium) | rsms.me/inter |
| mono-400.woff2, mono-600.woff2 | JetBrains Mono (Regular, SemiBold) | jetbrains.com/lp/mono |
| serif-it.woff2 | Instrument Serif (Italic) | github.com/Instrument/instrument-serif |

`metrics.json` holds glyph advance widths so the build scripts can lay out text precisely without extra dependencies.
