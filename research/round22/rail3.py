from html.parser import HTMLParser
from pathlib import Path

class T(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows=[]; self.row=None; self.cell=None
    def handle_starttag(self, tag, attrs):
        if tag=="tr": self.row=[]
        elif tag in ("td","th") and self.row is not None: self.cell=""
    def handle_endtag(self, tag):
        if tag in ("td","th") and self.cell is not None and self.row is not None:
            self.row.append(" ".join(self.cell.split())); self.cell=None
        elif tag=="tr" and self.row is not None:
            self.rows.append(self.row); self.row=None
    def handle_data(self, data):
        if self.cell is not None: self.cell += data

for name in ["mr_ygn-mlm_grid.html","mr_ygn-pyay_grid.html","mr_ygn-bgn_grid.html"]:
    p=Path("/workspace/myanmar-route-research16/sources")/name
    parser=T(); parser.feed(p.read_text(errors="ignore"))
    print("\n====", name, "rows", len(parser.rows))
    if parser.rows:
        print(" | ".join(parser.rows[0]))
