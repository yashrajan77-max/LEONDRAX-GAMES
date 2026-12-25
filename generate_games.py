#!/usr/bin/env python3
"""Discover browser games under games/ and generate games.json."""
import json, re
from pathlib import Path
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parent
VALID={'simulator','arcade','racing','sports','action','puzzle','other'}
SKIP={'template.html','readme.html'}
class Meta(HTMLParser):
    def __init__(self): super().__init__(); self.data={}; self.title=''; self.in_title=False
    def handle_starttag(self,t,a):
        a=dict(a)
        if t=='meta':
            k=(a.get('name') or a.get('property') or '').lower().strip()
            if k and 'content' in a:self.data[k]=a['content'].strip()
        if t=='title':self.in_title=True
    def handle_endtag(self,t):
        if t=='title':self.in_title=False
    def handle_data(self,d):
        if self.in_title:self.title+=d

def pretty(s):return re.sub(r'\s+',' ',re.sub(r'[-_]+',' ',s)).strip().title()
def main():
    base=ROOT/'games'; items=[]
    files=[p for p in ROOT.glob('*.html') if p.name.lower() not in {'index.html','404.html','template.html','readme.html'}]
    if base.exists():
      for p in base.rglob('*.html'):
        if p.name.lower() in SKIP:continue
        # A folder's index.html is a valid game entry; standalone html files are valid too.
        files.append(p)
    for p in sorted(set(files)):
        folder=p.parent
        meta_file=folder/'game.json' if p.name.lower()=='index.html' else p.with_suffix('.json')
        cfg={}
        if meta_file.exists():
          try:cfg=json.loads(meta_file.read_text(encoding='utf-8'))
          except Exception:cfg={}
        parser=Meta()
        try:parser.feed(p.read_text(encoding='utf-8',errors='replace')[:400000])
        except OSError:continue
        slug=p.parent.name if p.name.lower()=='index.html' else p.stem
        title=cfg.get('title') or parser.data.get('game-title') or parser.data.get('og:title') or parser.title.strip() or pretty(slug)
        desc=cfg.get('description') or parser.data.get('game-description') or parser.data.get('description') or 'Play now in your browser.'
        cat=str(cfg.get('category') or parser.data.get('game-category') or ('simulator' if 'simulator' in slug.lower() else 'arcade' if 'snake' in slug.lower() else 'other')).lower()
        if cat not in VALID:cat='other'
        rel=p.relative_to(ROOT).as_posix()
        item={'id':rel,'title':str(title),'description':str(desc),'category':cat,'url':rel,'tags':cfg.get('tags',[]),'featured':bool(cfg.get('featured',False)),'added':str(cfg.get('added',''))}
        cover=cfg.get('cover') or parser.data.get('game-cover')
        if cover and (folder/cover).exists():item['cover']=(folder/cover).relative_to(ROOT).as_posix()
        items.append(item)
    out={'updated_utc':__import__('datetime').datetime.now(__import__('datetime').timezone.utc).isoformat(),'games':items}
    (ROOT/'games.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f"Generated catalogue: {len(items)} game(s)")
if __name__=='__main__':main()
