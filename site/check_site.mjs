import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {runInNewContext} from 'node:vm';
import worker from './worker.mjs';

const origin='https://shetautnetjer.org';
const manifest=JSON.parse(await readFile(new URL('./manifest.json',import.meta.url),'utf8'));
const live=process.argv.includes('--live');
const editorial=JSON.parse(await readFile(new URL('./editorial-reports.json',import.meta.url),'utf8'));
const publicIndex=JSON.parse(await readFile(new URL('./public-source.json',import.meta.url),'utf8'));
const embedded=JSON.parse((await readFile(new URL('./worker.mjs',import.meta.url),'utf8')).match(/^const editorialReports = (.+);$/m)[1]);
assert.deepEqual(embedded,editorial,'standalone Worker data matches editorial record');
const editorialMeta=JSON.parse(await readFile(new URL('./editorial-meta.json',import.meta.url),'utf8'));
const embeddedMeta=JSON.parse((await readFile(new URL('./worker.mjs',import.meta.url),'utf8')).match(/^const editorialMeta = (.+);$/m)[1]);
assert.deepEqual(embeddedMeta,editorialMeta,'standalone Worker metadata matches editorial source');
// Only the 28 existing study IDs from protected main 7545311e00e66dd2e7984c8a6b3f05ddc447a3b4 predate the editorial record.
// New study pages must have a corresponding reviewed editorial entry, not merely a route and manifest item.
const legacyStudyIds = ["JT-04","EP-01","ADI-SWE-001","MEM-01","MEM-02","JT-06","JT-07","GEO-01","MOR-01","B-SPEC-05","PTAH-01","BSL-07","COG-06","TINY-AYA-06","TOPO-01","TINY-AYA-10","PILOT-ARCHIVE","COG-CODEX-02","TINY-AYA-18","TINY-AYA-17","EVOLVE-ULTRA-04","PTAH-08","COG-08","PTAH-18–25","PTAH-26–29","AYA-EVOLVE-04","MEM-05–07","MEM-08–10"];
function validateEditorialCoverage(manifestEntries, editorialEntries){
  const expected=[...legacyStudyIds,...editorialEntries.map(r=>r.id)];
  assert.equal(new Set(expected).size,expected.length,'legacy and editorial IDs are unique and disjoint');
  assert.deepEqual(manifestEntries.map(r=>r.id).sort(),expected.sort(),'manifest IDs match explicit legacy studies plus reviewed editorial records');
}
validateEditorialCoverage(manifest,editorial);
if(!live){
  assert.throws(()=>validateEditorialCoverage([...manifest,{id:'UNREVIEWED-STUDY'}],editorial),/manifest IDs match/);
  assert.throws(()=>validateEditorialCoverage(manifest,editorial.slice(1)),/manifest IDs match/);
  assert.throws(()=>validateEditorialCoverage(manifest,[...editorial,{id:legacyStudyIds[0]}]),/unique and disjoint/);
}
for (const r of editorial) {
  const match=r.evidence.match(/^https:\/\/github\.com\/shetautnetjer\/cognitive-harness-research\/blob\/[0-9a-f]{40}\/(findings\/[A-Za-z0-9-]+\.md)$/);
  assert.ok(match && publicIndex.reports.paths.includes(match[1]),r.id+' indexed public source');
  assert.deepEqual(manifest.find(m=>m.id===r.id),{id:r.id,path:r.path,heading:r.q,summary:r.p,evidence:r.evidence});
  assert.equal(r.info.length,4);assert.ok(r.info.every(x=>x.length>0));
}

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
const latestReports=[
  {
    "id": "QOC-01",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/d949d02cfc527133ae370b231c4dde1b1d7889e2/findings/QOC-01.md",
    "copy": "Checked routing scored 10.8066 mean simulated net utility versus 10.3975 for the adaptive graph. The fitted table matched a simple conditional rule; no generative-model comparison."
  },
  {
    "id": "TINY-AYA-11",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/c955753eb539147e4a60f50f0da11a7519a03f63/findings/TINY-AYA-11.md",
    "copy": "Depth-one growth scored 2,271/2,592 versus 2,267 for a preallocated specialist bank and 2,173 for wider single-model replay. Growth preserved earlier B/C predictions on return; the preallocated bank showed zero net B/C change. Extra recursion was not justified. Synthetic views, not live perception."
  },
  {
    "id": "TINY-AYA-12",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/2f18768a59ba846d56c07651875d1cd47d171518/findings/TINY-AYA-12.md",
    "copy": "Corrective feedback scored 1,070/1,440 correct versus outcome-only 1,001, but mean simulated net utility 0.525646 trailed the simple margin rule (0.583646). Extra oracle information and training prevent an equal-cost learning claim."
  },
  {
    "id": "BSL-09",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/475ccafa2e925e94d10973e2b012f771c51f6b53/findings/BSL-09-ultra-adaptation.md",
    "copy": "On a synthetic link task, both a routed adapter bank and exact support rule scored 72/72. Pooled continuation lost earlier A/B successes. The radial vision toy performed poorly; no general retention or SSL superiority."
  },
  {
    "id": "BSL-09-SEARCH",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/475ccafa2e925e94d10973e2b012f771c51f6b53/findings/BSL-09-boros-search.md",
    "copy": "On a fresh cost-first search split Boros found 12/12 feasible candidates versus 5/12 for simple hand ordering. All finalists scored 96/96 on the test; candidate discovery efficiency, not an accuracy gain."
  },
  {
    "id": "EVOLVE-ULTRA-01",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/475ccafa2e925e94d10973e2b012f771c51f6b53/findings/EVOLVE-ULTRA-01.md",
    "copy": "First held-out transfer fell from 23/28 frozen to 13/28 adapted. Later guarded adaptation scored 134/218 versus 120/218 frozen, retaining prior successes on that cohort. Fresh evaluation followed earlier exposure."
  },
  {
    "id": "ULTRA-SEM-01",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/475ccafa2e925e94d10973e2b012f771c51f6b53/findings/ULTRA-SEM-01.md",
    "copy": "Cosine plus supplied evidence eligibility scored 10/16 versus 6/16 for cosine. Authored exploratory cases; link scores do not establish factual truth."
  },
  {
    "id": "ULTRA-SEM-BOROS-01",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/475ccafa2e925e94d10973e2b012f771c51f6b53/findings/ULTRA-SEM-BOROS-01.md",
    "copy": "On 160 contextual questions, Boros, random and hand search each scored 134 with 26 avoidable deferrals. Exhaustive development choice scored 142 with 11 wrong; no unique learned-search win."
  }
];
function validateRecent(body) {
  const visible=removeNonContent(body);
  const block=visible.split('<div id="recent-reports">')[1]?.split('</div></div>')[0];
  assert.ok(block,'visible merged reports section');
  assert.equal((block.match(/<a href=/g)||[]).length,latestReports.length,'exactly eight merged report links');
  for (const report of latestReports) {
    assert.ok(block.includes('<a href="'+report.url+'"><small>'+report.id+'</small><span>'+report.copy+'</span></a>'),report.id+' pinned evidence and visible scoped result');
  }
}
validateRecent(home.body);
function validatePtah(body) {
  const content=removeNonContent(body);
  const block=content.split('<section id=code>')[1]?.split('</section>')[0];
  assert.ok(block,'code section');
  const release='https://github.com/shetautnetjer/ptah/releases/tag/v0.1.0-alpha.2';
  assert.ok(block.includes('href="https://github.com/shetautnetjer/LANG/releases/tag/v0.1.0-alpha.1">LANG v0.1.0-alpha.1 ↗'),'paired LANG CPU source card');
  assert.ok(block.includes('href="'+release+'">Ptah v0.1.0-alpha.2 ↗'),'primary Ptah release card');
  assert.ok(block.includes('Linux x86-64') && block.includes('verified value 18') && block.includes('stale evidence returns no value'),'release demo and platform');
  assert.ok(block.includes('https://github.com/shetautnetjer/cognitive-sdk/tree/f46536614e3ca285a7c58807fb5163f95c7f38ee') && block.includes('historical unmerged SDK draft'),'historical SDK draft and exact revision');
  assert.ok(block.includes('experimental prerelease') && block.includes('not a production security boundary'),'scope limits');
}
validatePtah(home.body);
if(!live) {
  assert.throws(()=>validatePtah(home.body.replace('Ptah v0.1.0-alpha.2 ↗','Old SDK draft')));
  assert.throws(()=>validatePtah(home.body.replace('historical unmerged SDK draft','current language')));
}
const archive=await get('/research/cognitive-development-pilots');
validateRecent(archive.body);
const followOnReports = [
  {
    "id": "COG-CODEX-01",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/e4074bcb1a127fd63b15d2729688ae1eca0b4141/findings/COG-CODEX-01.md",
    "copy": "All four configurations solved 4/4 historical bugs. Native Codex and the full stack tied on final correctness, not resource use; no demonstrated performance advantage."
  },
  {
    "id": "COG-CODEX-03",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/e4074bcb1a127fd63b15d2729688ae1eca0b4141/findings/COG-CODEX-03.md",
    "copy": "One-test coverage caught 57/81 regressions, with Boros tie-breaking 59/81. All six diagnostics missed 19."
  },
  {
    "id": "COG-CODEX-04",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/e4074bcb1a127fd63b15d2729688ae1eca0b4141/findings/COG-CODEX-04.md",
    "copy": "One novel test per edit exposed divergences on 1/6 edits with fixed inputs versus 4/6 with Codex-proposed inputs. Exploratory mutations; inference budgets differ."
  },
  {
    "id": "MEM-03/04",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/e4074bcb1a127fd63b15d2729688ae1eca0b4141/findings/MEM-03-04.md",
    "copy": "Boros scored 28/32 topic and 16/32 wording holdouts; post-hoc veto scored 20/32 wording and needs fresh tests."
  },
  {
    "id": "EVOLVE-ULTRA-02/03",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/e4074bcb1a127fd63b15d2729688ae1eca0b4141/findings/EVOLVE-ULTRA-02-03.md",
    "copy": "Guard gained 65 correct predictions but lost 14; later retirement flagged 57/84 and left 113 valid links inactive. Both rejected."
  },
  {
    "id": "TINY-AYA-13-MV–16",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/e4074bcb1a127fd63b15d2729688ae1eca0b4141/findings/TINY-AYA-13-MV-16.md",
    "copy": "Selective reasoning used 656 passes versus 2,284 in a prior control; simple late evidence remained a strong competing baseline. Synthetic costs."
  },
  {
    "id": "PTAH-15–17",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/e4074bcb1a127fd63b15d2729688ae1eca0b4141/findings/PTAH-15-17.md",
    "copy": "At 2,048 claims, one changed root reevaluated four; warm 2.35 ms versus full 5.76 ms. Synthetic in-memory benchmark, not end-to-end."
  },
  {
    "id": "FACTORY-RESEARCH-01",
    "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/e4074bcb1a127fd63b15d2729688ae1eca0b4141/findings/FACTORY-RESEARCH-01.md",
    "copy": "Installed-package tests exposed SDK/Ptah overlap and a missing Jev notice. Local optimization matched receipts; not merged or released."
  }
];
function validateFollowOn(body) {
  const visible=removeNonContent(body);
  const block=visible.split('<div id="reconciled-reports">')[1]?.split('</div></div>')[0];
  assert.ok(block,'visible follow-on research');
  assert.equal((block.match(/<a href=/g)||[]).length,followOnReports.length,'exactly eight follow-on links');
  for(const r of followOnReports) assert.ok(block.includes('<a href="'+r.url+'"><small>'+r.id+'</small><span>'+r.copy+'</span></a>'),r.id+' pinned report and copy');
  const updates=visible.match(/<section id="updates"[^>]*>([\s\S]*?)<\/section>/)?.[1];
  assert.ok(updates?.includes('These are local pilots.'),'pilot scope');
  for(const id of ['tiny-aya-18','tiny-aya-17','evolve-ultra-04','ptah-08','cog-08']) assert.ok(updates.includes('href="/research/'+id+'"'),id+' direct study link');
}
validateFollowOn(home.body);
validateFollowOn(archive.body);
const newest=removeNonContent((await get('/research/tiny-aya-18')).body);
for(const result of ['0.40171','2,309','missed 792','694 false alarms','34,560 earlier']) assert.ok(newest.includes(result),'T18 visible result/control '+result);
if(!live) {
  assert.throws(()=>validateFollowOn(home.body.replace(followOnReports[0].url,'https://example.invalid/report')));
  assert.throws(()=>validateFollowOn(archive.body.replace(followOnReports[7].copy,'')));
  assert.throws(()=>validateFollowOn(home.body.replace('href="/research/tiny-aya-18"','href="/"')));
}

if(!live) {
  assert.throws(()=>validateRecent(home.body.replace(latestReports[0].copy,'')));
  assert.throws(()=>validateRecent(archive.body.replace(latestReports[7].url,'https://example.invalid/report')));
}
const currentPaths = ["/research/ptah-18-25", "/research/ptah-26-29", "/research/aya-evolve-04", "/research/mem-05-07", "/research/mem-08-10"];
const priorEvolveLinks = [{"id": "AYA-EVOLVE-01", "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/2ce94e0879209b5700e3b2a9fc71a69eba85471e/findings/AYA-EVOLVE-01.md", "label": "Replacement lost 22 catches that coverage retained."}, {"id": "AYA-EVOLVE-02", "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/2ce94e0879209b5700e3b2a9fc71a69eba85471e/findings/AYA-EVOLVE-02.md", "label": "A second learned check added seven catches; matched coverage added eight."}, {"id": "AYA-EVOLVE-03", "url": "https://github.com/shetautnetjer/cognitive-harness-research/blob/2ce94e0879209b5700e3b2a9fc71a69eba85471e/findings/AYA-EVOLVE-03.md", "label": "Boros and matched coverage each added 20 catches on 95 calls."}];
function validateCurrent(body) {
  const visible=removeNonContent(body);
  const section=visible.match(/<section id="current-research"[^>]*>([\s\S]*?)<\/section>/)?.[1];
  assert.ok(section,'current research section');
  assert.ok(section.includes('Merged source, private experiments and draft changes remain distinct.'));
  for(const path of currentPaths) assert.ok(section.includes('href="'+path+'"'),path+' current research link');
  for(const r of priorEvolveLinks) assert.ok(section.includes('href="'+r.url+'"><small>'+r.id+'</small><span>'+r.label+'</span>'),r.id+' pinned report');
  assert.ok(section.includes('94c480c3e51a437881c97c24888e61e266dc192b')&&section.includes('Earlier experimental alpha.1 download'));
}
validateCurrent(home.body);
validateCurrent(archive.body);
if(!live) {
  assert.throws(()=>validateCurrent(home.body.replace('href="'+currentPaths[0]+'"','href="/"')));
  assert.throws(()=>validateCurrent(archive.body.replace(priorEvolveLinks[0].url,'https://example.invalid/report')));
}

const ptahRoute='/engineering/ptah/';
const developer=await get(ptahRoute);
const releaseUrl='https://github.com/shetautnetjer/ptah/releases/download/v0.1.0-alpha.2/';
const releasedRevision='49b46c22e40bbf5b3db8c068e8fadf86eaccf746';
function validateDeveloper(res) {
  assert.equal(res.status,200,'Get Ptah route');
  const body=removeNonContent(res.body);
  assert.ok(body.includes('rel="canonical" href="'+origin+ptahRoute+'"'));
  assert.ok(!/noindex/i.test(res.headers.get('x-robots-tag')||''));
  assert.ok(body.includes('<h1>Get Ptah</h1>'));
  for(const name of ['ptah-0.1.0-alpha.2-Linux-x86_64.tar.gz','SHA256SUMS.txt']) assert.ok(body.includes('href="'+releaseUrl+name+'"'),name);
  assert.ok(body.includes('href="https://github.com/shetautnetjer/ptah/releases/tag/v0.1.0-alpha.2">Release notes'));
  for(const path of ['docs/ptah-language.md','docs/parallel.md','docs/incremental.md','docs/inventories.md','LICENSE']) assert.ok(body.includes('href="https://github.com/shetautnetjer/ptah/blob/'+releasedRevision+'/'+path+'"'),path+' release revision');
  assert.ok(body.includes('href="https://github.com/shetautnetjer/LANG/releases/tag/v0.1.0-alpha.1">LANG source release and setup'));
  assert.ok(!body.includes('releases/download/v0.1.0-alpha.1/'),'no stale primary developer assets');
  for(const text of ['Ubuntu 24.04 Linux x86-64','libgit2.so.1.7','did not load there','tar -xzf ptah-0.1.0-alpha.2-Linux-x86_64.tar.gz','cd ptah-0.1.0-Linux','sha256sum -c SHA256SUMS.txt','./bin/ptah --check share/ptah/examples/budget.ptah','./bin/ptah --run share/ptah/examples/budget.ptah share/ptah/examples/current.snapshot --contract share/ptah/examples/host.contract','./bin/ptah --run share/ptah/examples/budget.ptah share/ptah/examples/stale.snapshot --contract share/ptah/examples/host.contract','value 18','null','exit 2','find_package(Ptah REQUIRED)','Ptah::core Ptah::parallel','MITNC-1.0','not a production security boundary','not included in alpha.1','d621e97b63da8227f6ed6edd4db15de430df6ed0',releasedRevision,'not a prebuilt binary','Separate archive and checksum']) assert.ok(body.includes(text),text);
}
validateDeveloper(developer);
validateDeveloper(await get('/engineering/ptah'));
assert.ok(navigable.includes('href="'+ptahRoute+'">Get Ptah</a>'),'homepage Get Ptah navigation');
if(!live) {
  assert.throws(()=>validateDeveloper({...developer,body:developer.body.replace(releaseUrl+'SHA256SUMS.txt','https://example.invalid/checksum')}));
  assert.throws(()=>validateDeveloper({...developer,body:developer.body.replace('not included in alpha.1','included in alpha.1')}));
  assert.throws(()=>validateDeveloper({...developer,body:developer.body.replace(releasedRevision+'/docs/parallel.md','d621e97b63da8227f6ed6edd4db15de430df6ed0/docs/parallel.md')}));
  assert.throws(()=>validateDeveloper({...developer,body:developer.body.replace('tar -xzf ptah-0.1.0-alpha.2-Linux-x86_64.tar.gz','tar -xzf ptah-0.1.0-Linux.tar.gz')}));
}
const expected=['/','/engineering/',ptahRoute,...manifest.map(x=>x.path)].map(p=>origin+p).sort();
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
  const script=await get('/universe.js');
  assert.equal(script.status,200);
  // A failed 2D canvas must not prevent unrelated controls from initializing.
  const el=(text='')=>({textContent:text,style:{},attrs:{},setAttribute(k,v){this.attrs[k]=String(v);}});
  const motion=el('Pause motion'), phase=el(), box=el(), explain=el('System 0: Verify');
  const canvas={getContext:()=>null,nextElementSibling:{style:{}}};
  const buttons=[el(),el(),el()];
  const paperSmall=el(),paperTitle=el(),paperCopy=el(),paperLink=el();
  const dots=[{...el(),dataset:{id:'ONE',result:'First'},title:'One',href:'/research/one'},
              {...el(),dataset:{id:'TWO',result:'Second'},title:'Two',href:'/research/two'}];
  const elements={'.cosmos canvas':canvas,'#motion':motion,'#phase':phase,'#lattice':box,
    '#explain':explain,'#paper small':paperSmall,'#paper h3':paperTitle,'#paper p':paperCopy,'#paper a':paperLink};
  const document={querySelector:s=>elements[s],querySelectorAll:s=>s==='#layers button'?buttons:s==='#chart a'?dots:[]};
  runInNewContext(script.body,{document,window:{},matchMedia:()=>({matches:true})},{timeout:1000});
  assert.equal(paperTitle.textContent,'One','atlas initializes with no 2D or WebGL');
  buttons[1].onclick();
  assert.equal(buttons[1].attrs['aria-pressed'],'true','layers remain interactive');
  dots[1].onclick({preventDefault(){}});
  assert.equal(paperTitle.textContent,'Two','atlas preview remains interactive');
  assert.equal(paperLink.href,'/research/two');
  assert.equal(phase.hidden,true,'SVG fallback hides unusable phase control');
  assert.ok(box.innerHTML.includes('<svg'),'static crystal fallback');
  assert.ok(motion.textContent.includes('Play'),'reduced motion respected without 2D');
  motion.onclick();
  assert.ok(motion.textContent.includes('Pause'),'motion control still operates');
}
console.log((live?'Live':'Local')+' site: '+manifest.length+' study/archive pages; original constellation, visible evidence and sitemap verified.');
