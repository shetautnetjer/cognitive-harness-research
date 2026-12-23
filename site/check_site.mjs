import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import worker from './worker.mjs';

const origin='https://shetautnetjer.org';
const manifest=JSON.parse(await readFile(new URL('./manifest.json',import.meta.url),'utf8'));
const live=process.argv.includes('--live');
const userAgent='ShetautResearchCI/1.0 (+https://shetautnetjer.org)';
async function get(path) {
  const req=new Request(origin+path,{headers:{'User-Agent':userAgent},signal:AbortSignal.timeout(20000)});
  const res=live?await fetch(req):await worker.fetch(req);
  return {status:res.status,headers:res.headers,body:await res.text()};
}
function removeNonContent(html) {
  return html.replace(/<!--[\s\S]*?-->/g,'').replace(/<(script|style|template|noscript)\b[^>]*>[\s\S]*?<\/\1>/gi,'');
}
function validateArticle(s,res) {
  assert.equal(res.status,200,s.id+' HTTP status');
  const html=removeNonContent(res.body);
  assert.ok(!/\bnoindex\b/i.test(res.headers.get('x-robots-tag')||''),s.id+' header noindex');
  for(const meta of html.match(/<meta\b[^>]*>/gi)||[]) {
    if(/\b(?:robots|googlebot)\b/i.test(meta)) assert.ok(!/\bnoindex\b/i.test(meta),s.id+' meta noindex');
  }
  assert.ok(html.includes('rel="canonical" href="'+origin+s.path+'"'),s.id+' canonical');
  const main=html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/i)?.[1]||'';
  assert.ok(main.includes('<h1>'+s.heading+'</h1>'),s.id+' heading');
  assert.ok(main.includes('<p>'+s.summary+'</p>'),s.id+' visible summary');
  assert.ok(main.includes('href="'+s.evidence+'"'),s.id+' evidence link');
  assert.ok(main.includes('<h2>Why it matters</h2>')&&main.includes('<h2>Proposed follow-up</h2>'),s.id+' limitations and next test');
}
assert.equal(new Set(manifest.map(x=>x.id)).size,manifest.length);
assert.equal(new Set(manifest.map(x=>x.path)).size,manifest.length);
const home=await get('/'), sitemap=await get('/sitemap.xml'), robots=await get('/robots.txt');
assert.equal(home.status,200);assert.equal(sitemap.status,200);assert.equal(robots.status,200);
assert.ok(robots.body.includes('Sitemap: '+origin+'/sitemap.xml'));
const navigable=removeNonContent(home.body);
assert.equal((navigable.match(/data-id="/g)||[]).length,14,'original constellation');
assert.ok(navigable.includes('id="latest"'),'visible latest research section');
const expected=['/',...manifest.map(x=>x.path)].map(p=>origin+p).sort();
const actual=[...sitemap.body.matchAll(/<loc>(.*?)<\/loc>/g)].map(x=>x[1]).sort();
assert.deepEqual(actual,expected,'sitemap coverage and uniqueness');
for(let i=0;i<manifest.length;i+=4) {
  await Promise.all(manifest.slice(i,i+4).map(async s=>{
    assert.ok(navigable.includes('href="'+s.path+'"'),s.id+' direct homepage link');
    validateArticle(s,await get(s.path));
  }));
}
if(!live) {
  const s=manifest[0],valid=await get(s.path);
  assert.throws(()=>validateArticle(s,{...valid,body:valid.body.replace(/<main\b[^>]*>[\s\S]*?<\/main>/i,'<main><!--'+s.summary+'--></main>')}));
  assert.throws(()=>validateArticle(s,{...valid,body:valid.body.replace('<title>','<meta name="robots" content="noindex"><title>')}));
  const headers=new Headers(valid.headers);headers.set('x-robots-tag','noindex');
  assert.throws(()=>validateArticle(s,{...valid,headers}));
  assert.equal((await get('/not-a-study')).status,404);
  assert.equal((await get('/universe.js')).status,200);
}
console.log((live?'Live':'Local')+' site: '+manifest.length+' study/archive pages; original constellation, visible evidence and sitemap verified.');
