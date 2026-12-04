// Tailwind preset. Built by `growth brand-kit build` from brand/brand.json: change brand/brand.overrides.json, not this file.
// Use it:  presets: [require('./brand/exports/tailwind.brand.cjs')]
module.exports = {
  "theme": {
    "extend": {
      "colors": {
        "background": "#0A0E12",
        "surface": "#121A22",
        "text": "#E9EFF3",
        "muted": "#8A99A6",
        "primary": {
          "DEFAULT": "#F5A524",
          "50": "#FEF8ED",
          "100": "#FDF1DC",
          "200": "#FCE2B9",
          "300": "#FAD292",
          "400": "#F8BE61",
          "500": "#F5A524",
          "600": "#D38E1F",
          "700": "#B0771A",
          "800": "#8E6015",
          "900": "#67450F",
          "foreground": "#0A0E12"
        },
        "accent": {
          "DEFAULT": "#2BD4A8",
          "50": "#EEFCF8",
          "100": "#DDF8F1",
          "200": "#BBF1E3",
          "300": "#95EAD4",
          "400": "#66E0C0",
          "500": "#2BD4A8",
          "600": "#25B690",
          "700": "#1F9979",
          "800": "#197B61",
          "900": "#125947"
        },
        "border": "#27343F",
        "link": "#F5A524",
        "success": {
          "DEFAULT": "#15803D",
          "50": "#ECF5EF",
          "100": "#DAEBE0",
          "200": "#B4D6C1",
          "300": "#8AC09E",
          "400": "#57A473",
          "500": "#15803D",
          "600": "#126E34",
          "700": "#0F5C2C",
          "800": "#0C4A23",
          "900": "#09361A"
        },
        "warning": {
          "DEFAULT": "#B45309",
          "50": "#F9F1EB",
          "100": "#F3E3D8",
          "200": "#E7C8B0",
          "300": "#DAA984",
          "400": "#C9834E",
          "500": "#B45309",
          "600": "#9B4708",
          "700": "#823C06",
          "800": "#683005",
          "900": "#4C2304"
        },
        "error": {
          "DEFAULT": "#B91C1C",
          "50": "#F9EDED",
          "100": "#F4DBDB",
          "200": "#E9B6B6",
          "300": "#DC8E8E",
          "400": "#CD5C5C",
          "500": "#B91C1C",
          "600": "#9F1818",
          "700": "#851414",
          "800": "#6B1010",
          "900": "#4E0C0C"
        },
        "neutral": {
          "50": "#FDFEFE",
          "100": "#FBFCFD",
          "200": "#F8FAFB",
          "300": "#F4F7F9",
          "400": "#EFF3F6",
          "500": "#E9EFF3",
          "600": "#C8CED1",
          "700": "#A8ACAF",
          "800": "#878B8D",
          "900": "#626466"
        }
      },
      "fontFamily": {
        "heading": [
          "Space Grotesk",
          "system-ui",
          "sans-serif"
        ],
        "body": [
          "Inter",
          "system-ui",
          "sans-serif"
        ],
        "mono": [
          "JetBrains Mono",
          "ui-monospace",
          "SFMono-Regular",
          "Menlo",
          "monospace"
        ]
      },
      "fontSize": {
        "h1": [
          "75.2px",
          {
            "lineHeight": "0.98",
            "fontWeight": "600",
            "letterSpacing": "-2.63px"
          }
        ],
        "h2": [
          "46.4px",
          {
            "lineHeight": "1.04",
            "fontWeight": "600",
            "letterSpacing": "-0.93px"
          }
        ],
        "h3": [
          "11.2px",
          {
            "lineHeight": "1.6",
            "fontWeight": "600",
            "letterSpacing": "3.58px"
          }
        ],
        "h4": [
          "16px",
          {
            "lineHeight": "1.6",
            "fontWeight": "600"
          }
        ],
        "h5": [
          "16.96px",
          {
            "lineHeight": "1.3",
            "fontWeight": "700"
          }
        ],
        "h6": [
          "16.96px",
          {
            "lineHeight": "1.3",
            "fontWeight": "700"
          }
        ],
        "body": [
          "16.96px",
          {
            "lineHeight": "1.6",
            "fontWeight": "400"
          }
        ],
        "small": [
          "11.01px",
          {
            "lineHeight": "1.6",
            "fontWeight": "400",
            "letterSpacing": "0.28px"
          }
        ]
      },
      "borderRadius": {
        "control": "8px",
        "card": "16px",
        "pill": "9999px"
      },
      "boxShadow": {
        "sm": "rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(16, 18, 40, 0.08) 0px 1px 2px 0px",
        "md": "rgb(245, 165, 36) 0px 0px 8px 0px",
        "lg": "rgba(0, 0, 0, 0.9) 0px 30px 70px -42px, rgba(255, 255, 255, 0.03) 0px 1px 0px 0px inset"
      }
    }
  }
};
