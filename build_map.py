"""Build a static wedding geography dashboard. All coordinates are approximate."""
import csv
import math
from pathlib import Path
from html import escape
from urllib.parse import urlencode
import folium
from folium.plugins import MarkerCluster, Fullscreen

ROOT = Path(__file__).resolve().parent

def read_points(filename):
    with (ROOT / filename).open(newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row['latitude'] = float(row['latitude'])
        row['longitude'] = float(row['longitude'])
        if not (-90 <= row['latitude'] <= 90 and -180 <= row['longitude'] <= 180):
            raise ValueError(f"Invalid coordinates: {row['name']}")
    return rows

def point(row):
    return row['latitude'], row['longitude']

def miles(a, b):
    """Haversine great-circle distance, not road mileage."""
    p, q = map(math.radians, (a[0], b[0]))
    d = q-p
    l = math.radians(b[1]-a[1])
    h = math.sin(d/2)**2 + math.cos(p)*math.cos(q)*math.sin(l/2)**2
    return 3958.76*2*math.asin(math.sqrt(min(1,max(0,h))))

def main():
    venues = read_points('venues.csv')
    regions = read_points('family_regions.csv')
    m = folium.Map(tiles='OpenStreetMap', control_scale=True)
    colors = {'Preferred':'green','Candidate':'blue','Exploratory':'gray'}
    groups = {g: MarkerCluster(name=g, show=g!='Exploratory').add_to(m) for g in colors}
    family = folium.FeatureGroup(name='Family regions').add_to(m)
    for r in regions:
        folium.Marker(point(r), tooltip=r['name'], popup='Approximate regional reference only', icon=folium.Icon(color='red',icon='home')).add_to(family)
    for v in venues:
        rows = ''.join(f'<tr><td>{escape(r["name"])}</td><td>{miles(point(v),point(r)):.0f} mi</td></tr>' for r in regions)
        links = ''.join(f'<li><a target="_blank" rel="noopener" href="https://www.google.com/maps/dir/?{escape(urlencode({"api":1,"origin":r["name"].replace(" (Georgetown proxy)"," Georgetown"),"destination":v["name"]+", "+v["location"],"travelmode":"driving"}))}">{escape(r["name"])}</a></li>' for r in regions)
        popup = f'<h3>{escape(v["name"])}</h3><p>{escape(v["location"])} · Approximate pin</p><b>Straight-line distances</b><table>{rows}</table><p>Driving directions:</p><ul>{links}</ul>'
        folium.Marker(point(v), tooltip=v['name'], popup=folium.Popup(popup,max_width=390),icon=folium.Icon(color=colors[v['group']],icon='flag')).add_to(groups[v['group']])
    for r in regions:
        layer = folium.FeatureGroup(name='Distance lines: '+r['name'],show=False).add_to(m)
        for v in venues:
            folium.PolyLine([point(r),point(v)],color='#64748b',weight=1,opacity=.5,tooltip=f'{v["name"]}: {miles(point(r),point(v)):.0f} mi straight-line').add_to(layer)
    m.fit_bounds([point(r) for r in venues+regions])
    Fullscreen().add_to(m)
    folium.LayerControl(collapsed=False).add_to(m)
    m.get_root().html.add_child(folium.Element('''<div style="position:fixed;bottom:25px;left:12px;z-index:9999;background:white;padding:12px;border-radius:8px;box-shadow:0 1px 6px #888;max-width:280px;font:13px Arial"><b>Wedding geography | planning preview</b><br>Green: preferred · Blue: candidate<br>Gray: exploratory (toggle on)<br>Red: family region<br>All pins approximate; distances are straight-line.<br>Southern DE uses Georgetown as a proxy.</div>'''))
    m.save(str(ROOT/'index.html'))
    with (ROOT/'distances.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['Venue','Location','Group']+[r['name']+' (straight-line miles)' for r in regions]+['Equal-weight mean miles'])
        for v in venues:
            ds=[miles(point(v),point(r)) for r in regions]
            w.writerow([v['name'],v['location'],v['group']]+[round(d,1) for d in ds]+[round(sum(ds)/len(ds),1)])

if __name__ == '__main__':
    main()
