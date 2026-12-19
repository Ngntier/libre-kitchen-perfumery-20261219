import os

ENTRY = """Libre-inspired kitchen perfume, one 30g bottle (inspired-by, not the proprietary formula)
Top: lavender EO 1.2g, mandarin EO 0.9g, blackcurrant absolute 0.3g, petitgrain EO 0.6g
Heart: lavender EO 1.5g, orange blossom absolute 0.9g, jasmine absolute 0.6g
Base: white musk fragrance oil 1.2g, vanilla oleoresin 0.9g, cedarwood EO 0.9g, ambergris fragrance oil 0.6g (EO=essential oil)
Carrier: perfumer's alcohol 20.4g
Tools: 0.01g kitchen scale, small glass beaker, pipettes, 30ml amber spray bottle.
Mix: weigh base, then heart, then top into the alcohol in clean glass; stir gently, seal tightly.
Macerate 14 days dark, shake daily; rest 2 days, filter via coffee paper into spray bottle.
Safety: patch-test on inner elbow 24 hours; stop if irritation appears."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
