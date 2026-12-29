from html.parser import HTMLParser
from pathlib import Path

class T(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows=[]
        self.row=None
        self.cell=None
    def handle_starttag(self, tag, attrs):
        if tag=="tr":
            self.row=[]
        elif tag in ("td","th") and self.row is not None:
            self.cell=""
    def handle_endtag(self, tag):
        if tag in ("td","th") and self.cell is not None and self.row is not None:
            self.row.append(self.cell.strip())
            self.cell=None
        elif tag=="tr" and self.row is not None:
            self.rows.append(self.row)
            self.row=None
    def handle_data(self, data):
        if self.cell is not None:
            self.cell += data

p=Path("/workspace/myanmar-route-research16/sources/mr_ygn-mdy_grid.html")
parser=T()
parser.feed(p.read_text(errors="ignore"))
print("rows", len(parser.rows))
for row in parser.rows:
    print(" | ".join(row)[:400])
