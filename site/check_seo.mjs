import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import worker from './worker.mjs';
const origin='https://shetautnetjer.org';
const manifest=JSON.parse(await readFile(new URL('./manifest.json',import.meta.url),'utf8'));
const snapshot=JSON.parse(await readFile(new URL('./public-source.json',import.meta.url),'utf8'));
const live=process.argv.includes('--live');
async function get(p){const req=new Request(origin+p,{signal:AbortSignal.timeout(20000),headers:{'User-Agent':'ShetautResearchCI/1.0'}});const res=live?await fetch(req):await worker.fetch(req);return {status:res.status,body:await res.text()}}
const routes=['/','/engineering/','/engineering/ptah/',...manifest.map(x=>x.path)];
function validateStructured(b,p){
 const blocks=[...b.matchAll(/<script\b[^>]*type=["']application\/ld\+json["'][^>]*>([\s\S]*?)<\/script>/gi)];
 assert.equal(blocks.length,1,p+' exactly one JSON-LD block');
 const obj=JSON.parse(blocks[0][1]);assert.equal(obj.url,origin+p);assert.equal(obj['@context'],'https://schema.org');
 assert.equal(obj['@type'],p==='/'?'WebSite':p.startsWith('/research/')?'Article':'WebPage');
}
const titles=new Set(), descriptions=new Set();
for (const p of routes){
 const r=await get(p);assert.equal(r.status,200,p+' indexable');
 const b=r.body, t=b.match(/<title>([^<]+)<\/title>/g), d=b.match(/<meta name="description" content="[^"]+">/g);
 assert.equal(t?.length,1,p+' unique title tag');assert.equal(d?.length,1,p+' unique description tag');
 assert.ok(!titles.has(t[0]),p+' duplicate title');titles.add(t[0]);assert.ok(!descriptions.has(d[0]),p+' duplicate description');descriptions.add(d[0]);
 assert.equal((b.match(/rel="canonical"/g)||[]).length,1);assert.ok(b.includes('rel="canonical" href="'+origin+p+'"'));
 validateStructured(b,p);
}
const engineering=(await get('/engineering/')).body;
for(const r of snapshot.repositories){assert.ok(engineering.includes('https://github.com/shetautnetjer/'+r.name+'/tree/'+r.sha),r.name+' exact main source');}
for(const f of snapshot.reports.paths){assert.ok(engineering.includes('https://github.com/shetautnetjer/cognitive-harness-research/blob/'+snapshot.reports.sha+'/'+f),f+' pinned report');}
assert.ok(engineering.includes('Source revisions are not packaged releases'));
const sitemap=(await get('/sitemap.xml')).body;
for (const p of routes) assert.ok(sitemap.includes('<loc>'+origin+p+'</loc>'));
const editorialDate='2027-01-02';
assert.ok(sitemap.includes('<loc>'+origin+'/engineering/</loc><lastmod>'+[snapshot.updated,editorialDate].sort().at(-1)+'</lastmod>'));
assert.ok(engineering.includes('https://github.com/shetautnetjer/tla-cpp/tree/4f5ce5921104225238b2c3cd9e2cdaf49bd29ea1'));
assert.ok(engineering.includes('Public MIT experimental prototype'));
assert.ok(engineering.includes('not a proof of arbitrary C++ programs or a packaged release'));
const home=(await get('/')).body;assert.ok(home.includes('href="/engineering/"'));
if(!live)assert.throws(()=>validateStructured(home+'<script type="application/ld+json">{"url":"https://example.invalid"}</script>','/'));
assert.equal((await get('/missing-path')).status,404);
console.log('SEO: '+routes.length+' distinct canonical pages, JSON-LD, public source and report links validated.');
