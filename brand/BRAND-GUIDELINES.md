# FinOpsAid brand guidelines

Track the GitHub spend no one is metering — Copilot seats, AI credits, Actions, Codespaces & storage, attributed to teams, forecast and reconciled against your real bill.

Built by `growth brand-kit build` from `brand/brand.json` (read from http://localhost:5174 on 2026-12-01). Change a value with `growth brand-kit set <path> <value>`, then `growth brand-kit build`. The `source` column says where each value came from: `site` (read from the website), `override` (set by the owner) or `default` (nothing was found, so a standard choice was made).

## Colour

| Role | Hex | RGB | HSL | Source |
| --- | --- | --- | --- | --- |
| background | `#0A0E12` | rgb(10, 14, 18) | hsl(210, 29%, 5%) | override |
| surface | `#121A22` | rgb(18, 26, 34) | hsl(210, 31%, 10%) | override |
| text | `#E9EFF3` | rgb(233, 239, 243) | hsl(204, 29%, 93%) | override |
| muted | `#8A99A6` | rgb(138, 153, 166) | hsl(208, 14%, 60%) | override |
| primary | `#F5A524` | rgb(245, 165, 36) | hsl(37, 91%, 55%) | site |
| onPrimary | `#0A0E12` | rgb(10, 14, 18) | hsl(210, 29%, 5%) | site |
| accent | `#2BD4A8` | rgb(43, 212, 168) | hsl(164, 66%, 50%) | site |
| border | `#27343F` | rgb(39, 52, 63) | hsl(208, 24%, 20%) | site |
| link | `#F5A524` | rgb(245, 165, 36) | hsl(37, 91%, 55%) | override |
| success | `#15803D` | rgb(21, 128, 61) | hsl(142, 72%, 29%) | default |
| warning | `#B45309` | rgb(180, 83, 9) | hsl(26, 90%, 37%) | default |
| error | `#B91C1C` | rgb(185, 28, 28) | hsl(0, 74%, 42%) | default |

**primary scale** (500 is the colour itself): 50 `#FEF8ED`, 100 `#FDF1DC`, 200 `#FCE2B9`, 300 `#FAD292`, 400 `#F8BE61`, 500 `#F5A524`, 600 `#D38E1F`, 700 `#B0771A`, 800 `#8E6015`, 900 `#67450F`

**accent scale** (500 is the colour itself): 50 `#EEFCF8`, 100 `#DDF8F1`, 200 `#BBF1E3`, 300 `#95EAD4`, 400 `#66E0C0`, 500 `#2BD4A8`, 600 `#25B690`, 700 `#1F9979`, 800 `#197B61`, 900 `#125947`

**success scale** (500 is the colour itself): 50 `#ECF5EF`, 100 `#DAEBE0`, 200 `#B4D6C1`, 300 `#8AC09E`, 400 `#57A473`, 500 `#15803D`, 600 `#126E34`, 700 `#0F5C2C`, 800 `#0C4A23`, 900 `#09361A`

**warning scale** (500 is the colour itself): 50 `#F9F1EB`, 100 `#F3E3D8`, 200 `#E7C8B0`, 300 `#DAA984`, 400 `#C9834E`, 500 `#B45309`, 600 `#9B4708`, 700 `#823C06`, 800 `#683005`, 900 `#4C2304`

**error scale** (500 is the colour itself): 50 `#F9EDED`, 100 `#F4DBDB`, 200 `#E9B6B6`, 300 `#DC8E8E`, 400 `#CD5C5C`, 500 `#B91C1C`, 600 `#9F1818`, 700 `#851414`, 800 `#6B1010`, 900 `#4E0C0C`

**neutral scale** (500 is the colour itself): 50 `#FDFEFE`, 100 `#FBFCFD`, 200 `#F8FAFB`, 300 `#F4F7F9`, 400 `#EFF3F6`, 500 `#E9EFF3`, 600 `#C8CED1`, 700 `#A8ACAF`, 800 `#878B8D`, 900 `#626466`

### Contrast (WCAG 2.2)

| Use | Pair | Ratio | Normal text | Large text |
| --- | --- | ---: | --- | --- |
| Body text on the page | `#E9EFF3` on `#0A0E12` | 16.7:1 | AAA | AAA |
| Body text on panels | `#E9EFF3` on `#121A22` | 15.13:1 | AAA | AAA |
| Muted text on the page | `#8A99A6` on `#0A0E12` | 6.63:1 | AA | AAA |
| Muted text on panels | `#8A99A6` on `#121A22` | 6.01:1 | AA | AAA |
| Links on the page | `#F5A524` on `#0A0E12` | 9.49:1 | AAA | AAA |
| Links on panels | `#F5A524` on `#121A22` | 8.6:1 | AAA | AAA |
| Button text on the primary colour | `#0A0E12` on `#F5A524` | 9.49:1 | AAA | AAA |
| Primary colour used as text or an icon | `#F5A524` on `#0A0E12` | 9.49:1 | AAA | AAA |
| Accent colour used as text or an icon | `#2BD4A8` on `#0A0E12` | 10.22:1 | AAA | AAA |
| Success message | `#15803D` on `#0A0E12` | 3.86:1 | fails AA | AA |
| Warning message | `#B45309` on `#0A0E12` | 3.86:1 | fails AA | AA |
| Error message | `#B91C1C` on `#0A0E12` | 2.99:1 | fails AA | fails |
| Primary button text, hover | `#E9EFF3` on `#F5A524` | 1.76:1 | fails AA | fails |
| Primary button text, focus | `#0A0E12` on `#F5A524` | 9.49:1 | AAA | AAA |
| Secondary button text (outlined) on the page | `#8A99A6` on `#0A0E12` | 6.63:1 | AA | AAA |

## Typography

- **heading**: Space Grotesk (`"Space Grotesk", system-ui, sans-serif`, weights 500, 600), source site
- **body**: Inter (`Inter, system-ui, sans-serif`, weights 400, 500, 600, 700), source site
- **mono**: JetBrains Mono (`"JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace`, weights 400, 500, 600, 700), source site

| Level | Size | Line height | Weight | Source |
| --- | ---: | ---: | ---: | --- |
| h1 | 75.2px | 0.98 | 600 | site |
| h2 | 46.4px | 1.04 | 600 | site |
| h3 | 11.2px | 1.6 | 600 | site |
| h4 | 16px | 1.6 | 600 | site |
| h5 | 16.96px | 1.3 | 700 | default |
| h6 | 16.96px | 1.3 | 700 | default |
| body | 16.96px | 1.6 | 400 | site |
| small | 11.01px | 1.6 | 400 | site |

## Buttons and links

- **primary, rest**: background #F5A524; color #0A0E12; font size 12.8px; font weight 600; height 38; padding 9px 15px; radius 8; shadow rgba(245, 165, 36, 0.4) 0px 0px 0px 1px, rgba(245, 165, 36, 0.6) 0px 8px 24px -8px
- **primary, hover**: background #F5A524; color #E9EFF3; shadow rgba(245, 165, 36, 0.6) 0px 0px 0px 1px, rgba(245, 165, 36, 0.7) 0px 12px 30px -8px; text decoration none; transform matrix(1, 0, 0, 1, 0, -1)
- **primary, focus**: background #F5A524; color #0A0E12; outline color #F5A524; outline offset 3; outline width 2; shadow rgba(245, 165, 36, 0.4) 0px 0px 0px 1px, rgba(245, 165, 36, 0.6) 0px 8px 24px -8px; text decoration none
- **secondary, rest**: border color #27343F; border width 1; color #8A99A6; font size 11.84px; font weight 500; height 30; padding 6px 13px; radius 999
- **secondary, hover**: border color #F5A524; border width 1; color #E9EFF3; text decoration none
- **secondary, focus**: border color #27343F; border width 1; color #8A99A6; outline color #F5A524; outline offset 3; outline width 2; text decoration none

The one call to action: **Demo**.

## Spacing, radius and shadow

- Grid unit: 8px; steps: 6px, 7px, 9px, 13px, 14px, 16px, 18px, 20px, 40px
- Radius control: 8px
- Radius card: 16px
- Radius pill: fully round
- Shadow sm: `rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(16, 18, 40, 0.08) 0px 1px 2px 0px`
- Shadow md: `rgb(245, 165, 36) 0px 0px 8px 0px`
- Shadow lg: `rgba(0, 0, 0, 0.9) 0px 30px 70px -42px, rgba(255, 255, 255, 0.03) 0px 1px 0px 0px inset`

## Logo

- Logo (svg, 24 x 24px on the site): `inline SVG in the page header`
- appleTouchIcon: `http://localhost:5174/apple-touch-icon.png`
- clearSpace: `0.5 x the logo height`
- favicon: `http://localhost:5174/favicon.svg`
- minHeight: `24`
- shareImage: `https://finopsaid.com/og-image.png`
- themeColor: `#0A0E12`
- Clear space: 0.5 x the logo height on every side; smallest height 24px.
- Do not stretch, squash or recolour it, and do not put it on a busy or low-contrast background.

## Voice and words

- Plain, concrete, written by someone who does the work. Short sentences. No filler words (seamless, unlock, leverage,

- Main call to action: Demo
- Other wordings on the site: See the demo, Talk to us about enterprise, Try with your org — free, Try with your org

## Contact facts

- Nothing yet: run `growth brand-scan`, then `growth brand-kit learn` again.

<!-- brand.json 4124eacbd76b -->
