# Wedding geography
Open index.html in a browser (internet needed for map tiles and JavaScript). All venue coordinates are provisional regional approximations, not verified parcel locations. Family regions are town-level, with Georgetown a proxy for southern Delaware. The 25-entry inventory is reconstructed from the older workbook and subsequent discussions, not a confirmed final 20. Exploratory venues are hidden by default. Excluded venues and remote NY residential options are not included. Distances are great-circle miles, not driving distances. Google Maps links provide driving directions separately.

## Rebuild
Run `python -m pip install -r requirements.txt`, then `python build_map.py`. Edit venues.csv or family_regions.csv to update the map. Do not add residential addresses to a public repository.

## GitHub Pages
Upload index.html to the root of a repository. In Settings > Pages select Deploy from a branch, main, / (root), and Save. Upload the Python and CSV files too if you want to maintain the source publicly. A public page exposes the family regions even if a layer is hidden. For private evaluation open the HTML locally instead.
