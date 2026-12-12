# Inclusive wedding map
Replace the old index.html in your GitHub Pages repository with this index.html. Upload the remaining files if you want to retain editable source. No build required for GitHub Pages. Internet required for Leaflet and map tiles.

Rebuild locally: pip install -r requirements.txt; python build_map.py.

Prices are lowest indicative package costs from prior research, not equivalent complete wedding budgets or confirmed 2028 quotes. Gray means no comparable guest-specific price, including packages below minimum guest count. Historical promotions and assumptions appear in popups and venues.csv. Full service and reception bundles are separate toggleable layers; micro-only leads are separate. Some discovery leads have not been independently verified. Coordinates are approximate town/area pins, not surveyed venue locations; nearby markers may overlap, zoom in. Family points are unchanged and publicly visible if published. Distances are straight-line; directions links use venue names. Georgetown is a proxy for southern Delaware.

Edit venues.csv to update package details and costs. Blank cost fields are unknown, never zero. Color thresholds: <=10000 green; >10000 through 15000 yellow; >15000 red. The 50/60/70 guest selector changes marker colors and tooltips. No actual booking or GitHub upload performed.

Philadelphia expansion: 23 new leads, researched December 12, 2026. New regional layers; approximate locality pins, not verified address coordinates. Gray includes minimum-count conflicts and incomplete prices; read popup. Falls Manor base rates for 60/70 only. Other published per-person rates remain in details until minimums and fees are known. philadelphia_venues.csv is a separate research extract, not required to render the map. Existing records retained without re-verification.
