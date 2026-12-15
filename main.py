# -*- coding: utf-8 -*-

import os

LINES = (
    "La Vie Est Belle Inspired Fragrance, 30.0g Total\n",
    "\n",
    "A gourmand floral scent of elegance and joy.\n",
    "Top: blackcurrant 0.7g, pear 0.8g\n",
    "Heart: iris 0.8g, jasmine 0.7g, orange blossom 0.6g\n",
    "Base: praline 0.9g, vanilla 0.7g, patchouli 0.3g, tonka bean 0.5g\n",
    "Carrier: perfumer's alcohol 24.0g\n",
    "Equipment: clean glass bottle, 0.1-gram scale\n",
    "\n",
    "1. Tare bottle to zero on scale; add alcohol.\n",
    "2. Re-tare between each oil; add base, then heart, then top.\n",
    "3. Swirl until clear, cap tightly, label with date, store away from flame.\n",
    "4. Macerate cool and dark fourteen days; shake gently daily.\n",
    "5. Rest two days, blotter test before decanting to spray.\n",
    "\n",
    "Perform a patch test on the inner elbow and wait 24 hours before regular use.\n"
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    content = "".join(LINES)
    
    if not (1 <= len(content) <= 800 and content.strip() and content.count(chr(10)) >= 5):
        raise ValueError("Invalid content length or empty content")
    
    primary_path = os.path.join(out_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            fallback_path = os.path.join("/output", "entry.txt")
            if fallback_path != primary_path:
                with open(fallback_path, "w", encoding="utf-8") as f:
                    f.write(content)
        except Exception:
            pass
            
    print(f"{primary_path} ({len(content)} chars)")

if __name__ == "__main__":
    main()
