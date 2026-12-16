import os

# Original inspired-by recipe: 200.0g batch, 8.0% fragrance load.
# Grams: wax 184.0 + fragrance 16.0 = 200.0; notes 6.0+5.0+3.0+2.0 = 16.0.
RECIPE = """Mahogany Teakwood Kitchen Candle - original inspired-by blend from public notes only, not the proprietary formula. One 200.0g soy candle in a 7cm heatproof vessel, for kitchen warmth.
Wax 184.0g (92.0%). Fragrance 16.0g (8.0% load, inside soy 6-10% safe range): rich mahogany 6.0g (3.0%, warm heart), black teakwood 5.0g (2.5%, dry woody base), dark oak 3.0g (1.5%, depth), frosted lavender 2.0g (1.0%, frosted top lift). Total 200.0g = 100%.
Wick: CD-12 cotton wick for 7cm vessel.
1. Center wick, fix with sticker, hold upright with a holder. 2. Melt wax in double boiler to 75C, stir occasionally. 3. Remove heat, cool to 60C, add fragrance, stir gently 2 min. 4. Warm vessel, pour slowly at 55C to avoid bubbles. 5. Cool undisturbed 4 hrs at room temperature. Cure 7-14 days before first burn. Trim wick to 5mm before lighting.
Safety: never leave burning candle unattended; keep from drafts, children, pets, flammables; stop at 1cm wax left."""

def main():
    # Deterministic output: fixed text, UTF-8, LF newlines, no trailing newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
