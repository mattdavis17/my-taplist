from flask import Flask, render_template, send_from_directory
from utilities.utils import load_taplist, get_hit_count
import os 

app = Flask(__name__)


# Sample taplist data
taplist = load_taplist("src/taplists/taplist.json")


# Simple SVGs for beer glass and hops
beer_glass_svg = '''
<svg width="40" height="60" viewBox="0 0 40 60">
  <rect x="10" y="10" width="20" height="40" rx="8" fill="#f9d776" stroke="#c2a04a" stroke-width="2"/>
  <ellipse cx="20" cy="10" rx="10" ry="6" fill="#fffbe6"/>
</svg>
'''

hops_svg = '''
<svg width="40" height="40" viewBox="0 0 40 40">
  <ellipse cx="20" cy="20" rx="12" ry="18" fill="#7fc97f" stroke="#4e7d4e" stroke-width="2"/>
  <ellipse cx="20" cy="12" rx="8" ry="6" fill="#a2d49d"/>
</svg>
'''

@app.route('/favicon.ico') 
def favicon(): 
    return send_from_directory(os.path.join(app.root_path, 'static/images'), 'favicon.ico', mimetype='image/vnd.microsoft.icon')

@app.route("/")
def taplist_page():
    return render_template(
        "index.html",
        taplist=taplist,
        beer_glass_svg=beer_glass_svg,
        hops_svg=hops_svg,
        view_count=get_hit_count()
    )

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
