from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
src=root/'src'
dist=root/'dist'/'server'
dist.mkdir(parents=True,exist_ok=True)
research=(src/'research.mjs').read_text().replace('export async function research','async function research')
html=json.dumps((src/'index.html').read_text())
guides=(src/'guides.json').read_text()
worker=research+'\nconst HTML='+html+';\nconst GUIDES='+guides+''';
const json=(data,status=200)=>new Response(JSON.stringify(data),{status,headers:{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store'}});
export default {async fetch(request){const u=new URL(request.url);if(u.pathname==='/api/guides')return json(GUIDES);if(u.pathname==='/api/research'){try{return json(await research(u.searchParams.get('q')||''))}catch(e){return json({error:e.message},400)}}if(u.pathname==='/')return new Response(HTML,{headers:{'Content-Type':'text/html; charset=utf-8','X-Content-Type-Options':'nosniff'}});return new Response('Not found',{status:404})}};
'''
(dist/'index.js').write_text(worker)
