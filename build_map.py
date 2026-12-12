"""Build GitHub Pages wedding map; town-level pins and provisional prices."""
import csv, math, json
from pathlib import Path
from html import escape
from urllib.parse import urlencode
import folium
from folium.plugins import Fullscreen
from branca.element import MacroElement, Template
ROOT=Path(__file__).resolve().parent
def read(name):
 with (ROOT/name).open(newline='',encoding='utf-8') as f: return list(csv.DictReader(f))
def point(r): return float(r['latitude']),float(r['longitude'])
def miles(a,b):
 p,q=map(math.radians,[a[0],b[0]]); d=q-p; l=math.radians(b[1]-a[1]); h=math.sin(d/2)**2+math.cos(p)*math.cos(q)*math.sin(l/2)**2
 return 3958.76*2*math.asin(math.sqrt(min(1,max(0,h))))
def main():
 vs,fs=read('venues.csv'),read('family_regions.csv'); m=folium.Map(tiles='OpenStreetMap',control_scale=True)
 def layer(v): return ('Philadelphia area — ' if v['location'].endswith(', PA') else 'Existing region — ')+v['package_type']
 groups={k:folium.FeatureGroup(name=k,show=True).add_to(m) for k in sorted({layer(v) for v in vs})}
 fam=folium.FeatureGroup(name='Family regions').add_to(m)
 for f in fs: folium.Marker(point(f),tooltip=f['name'],icon=folium.Icon(color='blue',icon='home')).add_to(fam)
 markers=[]
 for v in vs:
  prices=[int(v['cost'+str(n)]) if v['cost'+str(n)] else None for n in (50,60,70)]
  name=escape(v['name']); loc=escape(v['location']); details=escape(v['details']); source=f'<p><a href="{escape(v["source"],quote=True)}" target="_blank" rel="noopener">Package reference</a></p>' if v['source'] else '<p>Prior discovery list; source and package to verify.</p>'
  dist=''.join(f'<li>{escape(f["name"])}: {miles(point(v),point(f)):.0f} mi — <a target="_blank" rel="noopener" href="https://www.google.com/maps/dir/?{escape(urlencode(dict(api=1,origin=f["name"].replace(" (Georgetown proxy)"," Georgetown"),destination=v["name"]+", "+v["location"],travelmode="driving")))}">drive</a></li>' for f in fs)
  popup=f'<h3>{name}</h3><p>{loc} · {escape(v["package_type"])} · approximate pin</p><p>{details}</p><p>50 / 60 / 70 guests: '+ ' / '.join(f'${x:,}' if x is not None else 'TBD' for x in prices)+f'</p>{source}<b>Straight-line distances</b><ul>{dist}</ul><small>Not a confirmed 2028 quote; taxes and exclusions may apply.</small>'
  marker=folium.CircleMarker(point(v),radius=9,color='#333',weight=1,fill=True,fill_opacity=.9,fill_color='#888',tooltip=name,popup=folium.Popup(popup,max_width=420)).add_to(groups[layer(v)]); markers.append((marker.get_name(),name,prices))
 for f in fs:
  layer=folium.FeatureGroup(name='Distance lines: '+f['name'],show=False).add_to(m)
  for v in vs: folium.PolyLine([point(f),point(v)],color='#64748b',weight=1,opacity=.4).add_to(layer)
 m.fit_bounds([point(r) for r in vs+fs]); Fullscreen().add_to(m);folium.LayerControl(collapsed=True).add_to(m)
 panel='''<div style="position:fixed;bottom:20px;left:12px;z-index:9999;background:white;padding:12px;border-radius:8px;box-shadow:0 1px 6px #888;max-width:285px;font:13px Arial"><b>Inclusive wedding packages</b><br><label>Guests: <select id="guestCount"><option>50</option><option>60</option><option>70</option></select></label><br><span style="color:#15803d">●</span> ≤ $10k &nbsp; <span style="color:#eab308">●</span> $10k–15k<br><span style="color:#dc2626">●</span> > $15k &nbsp; <span style="color:#888">●</span> Quote TBD<br>Blue homes: family regions<br>Lowest indicative package price, not total wedding cost. Hover for cost; click for details. Pins approximate.</div>'''
 m.get_root().html.add_child(folium.Element(panel))
 macro=MacroElement(); macro._template=Template('{% macro script(this, kwargs) %}\n'+'''const weddingMarkers = ['''+','.join('{marker:'+a+',name:'+json.dumps(b)+',prices:'+json.dumps(c)+'}' for a,b,c in markers)+'''];
function updateWeddingPrices(){const n=Number(document.getElementById('guestCount').value);const i=[50,60,70].indexOf(n);for(const v of weddingMarkers){const p=v.prices[i];const color=p===null?'#888888':p<=10000?'#15803d':p<=15000?'#eab308':'#dc2626';v.marker.setStyle({fillColor:color});v.marker.setTooltipContent(v.name+' — '+(p===null?'Quote TBD':'Indicative from $'+p.toLocaleString('en-US'))+' ('+n+' guests)');}}
document.getElementById('guestCount').addEventListener('change',updateWeddingPrices);updateWeddingPrices();
{% endmacro %}''');m.add_child(macro);m.save(str(ROOT/'index.html'))
 with (ROOT/'distances.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['Venue','Location']+[r['name']+' (straight-line miles)' for r in fs]);w.writerows([[v['name'],v['location']]+[round(miles(point(v),point(r)),1) for r in fs] for v in vs])
if __name__=='__main__':main()
