import pathlib,re,json,sys
root=pathlib.Path(sys.argv[1])
removed={'showreel','brand-watch','pepsi','microsoft','abnaouna','mashareq-hajj','mastoura','qatami','hail','mashareq-voice','ghumaiqa'}
removed.update(p.stem for p in (root/'media/work').glob('*sanad*.mp4'))
yt_removed={'gvlRMBKgszQ','J2wJeYiiL8E','xc8E0PK3cIA','KqTF17c6SfU','9T-bPfJQTKY','UqMYiru8Hn0','18yQjohPv2A','LoChLU26UoU','XOgFw7A9b4k'}
for p in root.rglob('*.html'):
 if '.git' in p.parts:continue
 s=p.read_text(encoding='utf-8');orig=s
 for ident in removed:s=re.sub(r'^\s*\["'+re.escape(ident)+r'"[^\n]*\n','\n',s,flags=re.M)
 def filter_yt(m):
  arr=json.loads(m.group(1));arr=[x for x in arr if x[0] not in yt_removed];return 'const YT = '+json.dumps(arr,ensure_ascii=False)+';'
 s=re.sub(r'const YT = (\[.*?\]);',filter_yt,s,flags=re.S)
 s=s.replace('media/work/showreel.mp4','media/work/qatar-architecture-web.mp4').replace('media/work/showreel.jpg','media/work/qatar-architecture.jpg')
 s=s.replace('Showreel: highlights from my work','Qatar architecture film').replace('شوريل: لقطات من شغلي','فيلم معماري في قطر')
 s=re.sub(r'<span>(?:Sanad Platform|Mashareq Charity|Mastoura Charity|Abnaouna Charity|Hail Charity|منصة سند|جمعية مشارق|جمعية مستورة|جمعية ابناؤنا|جمعية حائل)</span>','',s)
 s=re.sub(r'<button[^>]*data-filter="charity"[^>]*>.*?</button>','',s)
 s=s.replace('Brands, charities and channels I’ve worked with','Selected brands and channels').replace('Ads for brands, campaigns for charities, and content for channels and platforms.','Ads for brands and content for channels and platforms.')
 s=s.replace('Search: Sanad, UAE, charity…','Search: motion, apps, UAE…')
 if s!=orig:p.write_text(s,encoding='utf-8')
for ident in removed:
 for p in (root/'media/work').glob(ident+'.*'):p.unlink()
print(json.dumps({'removed_media':sorted(removed)},ensure_ascii=False))
