"""Generate a beginner DIY Santal 33-inspired 100g perfume recipe."""

from decimal import Decimal
from pathlib import Path

FormulaItem = tuple[str, Decimal, Decimal]  # (name, batch_grams, neat_fraction)

TOP_NOTES: tuple[FormulaItem, ...] = (
    ("Cardamom EO", Decimal("0.8"), Decimal("1.0")),
    ("Violet leaf abs (10% dil)", Decimal("0.3"), Decimal("0.1")),
)

HEART_NOTES: tuple[FormulaItem, ...] = (
    ("Iris/orris butter (10% dil)", Decimal("1.4"), Decimal("0.1")),
    ("Leather (Suederal LT)", Decimal("1.2"), Decimal("1.0")),
    ("Papyrus (cypriol EO)", Decimal("0.6"), Decimal("1.0")),
)

BASE_NOTES: tuple[FormulaItem, ...] = (
    ("Australian sandalwood EO", Decimal("4.2"), Decimal("1.0")),
    ("Sandalore (creamy sandalwood)", Decimal("2.6"), Decimal("1.0")),
    ("Iso E Super", Decimal("2.4"), Decimal("1.0")),
    ("Virginia cedarwood EO", Decimal("2.2"), Decimal("1.0")),
    ("Ambroxan crystals", Decimal("1.5"), Decimal("1.0")),
    ("Guaiacwood EO (smoky)", Decimal("0.8"), Decimal("1.0")),
)

CARRIER: tuple[FormulaItem, ...] = (
    ("Perfumer's alcohol (190-proof SDA 40B)", Decimal("82.0"), Decimal("0.0")),
)


def _format_tier(items: tuple[FormulaItem, ...]) -> tuple[Decimal, str]:
    subtotal = sum((grams for _, grams, _ in items), Decimal("0.0"))
    parts = "; ".join(f"{name} {grams}g" for name, grams, _ in items)
    return subtotal, parts


def build_entry() -> str:
    top_g, top_str = _format_tier(TOP_NOTES)
    heart_g, heart_str = _format_tier(HEART_NOTES)
    base_g, base_str = _format_tier(BASE_NOTES)
    carrier_g, carrier_str = _format_tier(CARRIER)

    all_items = TOP_NOTES + HEART_NOTES + BASE_NOTES + CARRIER
    total_g = top_g + heart_g + base_g + carrier_g
    if total_g != Decimal("100.0"):
        raise ValueError(f"Formula must sum to 100.0g, got {total_g}g")

    neat_g = sum((grams * frac for _, grams, frac in all_items), Decimal("0.0"))
    neat_pct = neat_g.quantize(Decimal("0.1"))

    dissolve_g = Decimal("20")
    remainder_g = int(carrier_g - dissolve_g)
    if dissolve_g + remainder_g != carrier_g:
        raise ValueError("Carrier split does not match total carrier grams")

    lines = [
        f"SANTAL 33-INSPIRED PERFUME (100g EDP, ~{neat_pct}% neat; original DIY)",
        f"TOP ({top_g}g): {top_str}",
        f"HEART ({heart_g}g): {heart_str}",
        f"BASE ({base_g}g): {base_str}",
        f"CARRIER: {carrier_str} | TOTAL: {total_g}g",
        (
            "STEPS (0.01g scale, beaker, 1 pipette/oil, 120ml amber bottle): "
            f"1) Dissolve Ambroxan in {dissolve_g}g alcohol in bottle (warm sealed "
            "guaiacwood vial in warm water). 2) Tare beaker, weigh other aromatics, "
            f"swirl, pour in; rinse beaker with remaining {remainder_g}g alcohol. "
            "3) Cap, swirl 30s, label."
        ),
        (
            "CURE: Macerate 3-4 weeks in cool dark spot (swirl weekly; chill 24h & "
            "coffee-filter if hazy), then decant."
        ),
        (
            "SAFETY: Flammable; external use only, away from eyes/flames/kids/pets. "
            "Patch-test 1 spray on inner forearm 24-48h; stop if irritated."
        ),
    ]
    entry = "\n".join(lines)
    if not (1 <= len(entry) <= 1000):
        raise ValueError(f"Entry length {len(entry)} outside 1-1000 chars")
    if len(entry.encode("utf-8")) > 1000:
        raise ValueError("Entry UTF-8 byte length exceeds 1000")
    return entry


def main() -> None:
    entry = build_entry()
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
