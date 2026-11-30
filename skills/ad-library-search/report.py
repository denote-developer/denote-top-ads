"""Create a portable HTML report from one successful search.py JSON response."""
import argparse
import base64
import json
from datetime import date
from pathlib import Path

PAGE = r'''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer"><title>Ad Library · Denote</title>
<style>
:root{--green:#2eaf70;--ink:#323438;--muted:#686c72;--line:#e0e2e4;--pale:#e4f6ec;--columns:5}
*{box-sizing:border-box}body{margin:0;background:white;color:var(--ink);font:14px/1.45 Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}button,input,select{font:inherit;color:inherit}button,a,input,select{outline-offset:3px}button{cursor:pointer}button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid #138653}button{background:white;border:1px solid var(--line);border-radius:6px}button:hover{background:#f3f6f4}a{color:#148354}.app{padding:20px 24px}header{display:flex;align-items:center;gap:18px;flex-wrap:wrap}.tabs{display:flex;gap:2px;padding:4px;background:#f3f3f4;border-radius:9px}.tab{border:0;background:transparent;padding:6px 12px;white-space:nowrap}.tab[aria-pressed=true]{color:#198452;background:white;box-shadow:0 1px 3px #0001}.search{display:flex;align-items:center;border:1px solid var(--line);border-radius:8px;min-height:38px;flex:1;max-width:700px;min-width:240px}.search select{background:white;border:0;border-right:1px solid var(--line);margin:4px;padding:4px}.search input{border:0;min-width:0;width:100%;padding:7px;background:transparent}.summary{display:flex;gap:8px;align-items:baseline;color:var(--muted);margin:20px 0 14px;flex-wrap:wrap}.summary strong{color:#198452}.stamp{margin-left:auto;font-size:12px}.board{display:grid;grid-template-columns:repeat(var(--columns),minmax(0,1fr));gap:12px;align-items:start}.column{display:grid;gap:12px}.card{border:1px solid var(--line);border-radius:9px;overflow:hidden;background:white}.card:hover{border-color:#becdc4;box-shadow:0 3px 12px #182b2010}.head{padding:10px;display:flex;align-items:center;gap:8px}.avatar{flex:none;width:32px;height:32px;display:grid;place-items:center;border-radius:50%;color:#22724b;background:#e3f3e9;font-weight:700}.identity{min-width:0}.identity b,.foot b{display:block;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}.small{font-size:11px;color:var(--muted)}.more{margin-left:auto;padding:1px 7px}.date{font-size:11px;color:var(--muted);padding:0 10px 9px;border-bottom:1px solid #eef0ef}.copy{margin:9px 10px;font-size:12px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;overflow-wrap:anywhere}.media{width:100%;display:block;border:0;border-radius:0;padding:0;background:#f3f4f3;color:var(--muted)}.media img{display:block;width:100%;max-height:370px;object-fit:contain;margin:auto}.fallback{display:grid;place-items:center;min-height:85px;font-size:12px}.foot{padding:8px 9px 9px}.foot b{font-size:12px}.empty{text-align:center;padding:55px 10px;color:var(--muted)}dialog{border:1px solid var(--line);border-radius:14px;max-width:min(830px,94vw);width:100%;padding:0;color:var(--ink);max-height:90vh}dialog::backdrop{background:#15231eb0}.dialoghead{position:sticky;top:0;background:white;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line);padding:12px 18px}.dialoghead button{font-size:20px;padding:0 8px}.detail{display:grid;grid-template-columns:1fr 1fr;gap:18px;padding:18px}.detail img{width:100%;max-height:62vh;object-fit:contain;background:#f3f4f3;border-radius:6px}.detail h2{font-size:18px;margin:6px 0}.detail p{white-space:pre-wrap;overflow-wrap:anywhere}.detail code{overflow-wrap:anywhere}
.brand{display:flex;align-items:center;gap:10px;margin-right:12px;color:#18a769;font-size:23px;font-weight:750;letter-spacing:-.7px}.brand img{width:36px;height:36px}.avatar{object-fit:cover;background:#f4f6f5}.app{max-width:2100px;margin:auto}.bar{display:inline-block;height:7px;border-radius:5px;background:#30b775;margin-right:8px}.facts{display:grid;grid-template-columns:max-content 1fr;gap:7px 16px;font-size:13px}.facts dt{color:var(--muted)}.facts dd{margin:0;overflow-wrap:anywhere}.related{display:flex;gap:10px;border-top:1px solid var(--line);padding:12px 0}.related .avatar{width:30px;height:30px}.related p{margin:5px 0}.detail{grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr)}.detail>div{min-width:0}.detail .tabs{width:fit-content}.notice{color:var(--muted);padding:12px 0}table{border-collapse:collapse;width:100%}th,td{padding:7px;border-bottom:1px solid var(--line);text-align:left}td:last-child{width:60%}.detail h2{margin-top:15px}.detail .avatar{object-fit:cover}#detail-tabs{flex-wrap:wrap}
@media(max-width:1550px){:root{--columns:4}}@media(max-width:1150px){:root{--columns:3}}@media(max-width:850px){:root{--columns:2}.app{padding:14px}.detail{grid-template-columns:1fr}.detail img{max-height:32vh}}@media(max-width:540px){:root{--columns:1}header{gap:8px}.search{width:100%;flex-basis:100%}.brand{font-size:20px}.tabs{max-width:100%;overflow:auto}.tab{padding:5px 8px}}
</style>
<main class="app"><header><div class="brand"><img src="data:image/png;base64,__LOGO__" alt="">Denote</div><nav class="tabs" aria-label="Category"></nav><label class="search"><select id="field" aria-label="Search field"><option value="all">All</option><option value="advertiser">Advertiser</option><option value="body">Ad copy</option></select><input id="query" type="search" placeholder="Filter this report by ad copy or advertiser" aria-label="Filter this report"></label></header><div class="summary" aria-live="polite"><span id="total"></span><span class="stamp" id="stamp"></span></div><div class="board" id="board"></div><p class="empty" hidden>No creatives match this view.</p></main>
<dialog aria-label="Creative details"><div class="dialoghead"><b>Creative details</b><button id="close" aria-label="Close details">×</button></div><div class="detail"><div id="detail-preview"></div><div><nav class="tabs" id="detail-tabs" aria-label="Creative detail sections"></nav><div id="detail-content" aria-live="polite"></div></div></div></dialog>
<script type="application/json" id="snapshot">__SNAPSHOT__</script>
<script>
'use strict';
const data=JSON.parse(document.getElementById('snapshot').textContent);
const names={game:'Game',tools:'Tool',ecommerce:'eCom',all:'All'};
const rows=data.groups.flatMap(g=>g.items.map(r=>({...r,category:g.category})));
const $=s=>document.querySelector(s);
const make=(tag,text,cls)=>{const node=document.createElement(tag);if(text!=null)node.textContent=text;if(cls)node.className=cls;return node};
const key=r=>r.category+'|'+r.creative_key;
let scope=data.groups.length===1?data.groups[0].category:'all',columns=0;
function url(v){try{const u=new URL(v);return ['https:','http:'].includes(u.protocol)&&!u.username&&!u.password?u.href:''}catch{return ''}}
function day(v){if(!v)return '';const n=Number(v);const d=Number.isFinite(n)?new Date(n<1e12?n*1000:n):new Date(v);return Number.isNaN(d.getTime())?'':d.toISOString().slice(0,10)}
function dates(r){return [day(r.first_seen),day(r.last_seen)].filter(Boolean).join(' – ')}
function preview(r){const src=url(r.preview_url);const fallback=()=>make('span','Preview unavailable','fallback');if(!src)return fallback();const img=make('img');img.alt=r.title||r.advertiser||'Creative preview';img.loading='lazy';img.referrerPolicy='no-referrer';img.onerror=()=>img.replaceWith(fallback());img.src=src;return img}
const detailCache = new Map();
let activeRow = null;
let activeTab = 'Overview';

function valueText(value) {
  if (value == null || value === '') return '';
  if (Array.isArray(value)) return value.map(valueText).filter(Boolean).join(', ');
  if (typeof value === 'object') return valueText(value.name ?? value.label ?? value.code);
  return typeof value === 'number' ? value.toLocaleString('en-US') : String(value);
}

function facts(entries) {
  const list = make('dl', null, 'facts');
  for (const [label, value] of entries) {
    const text = valueText(value);
    if (text) list.append(make('dt', label), make('dd', text));
  }
  return list;
}

function avatar(row) {
  const src = url(row.avatar_url);
  if (!src) return null;
  const image = make('img', null, 'avatar');
  image.src = src;
  image.alt = '';
  image.referrerPolicy = 'no-referrer';
  image.onerror = () => image.remove();
  return image;
}

function overview(row, detail) {
  const basic = detail.basic || {};
  const creative = basic.creative || {};
  const perf = detail.performance || {};
  const panel = make('section');
  panel.append(make('h2', basic.advertiser?.name || row.advertiser || 'Creative overview'));
  const title = creative.title || row.title;
  const copy = creative.body || creative.message || row.body;
  if (title) panel.append(make('h3', title));
  if (copy) panel.append(make('p', copy));
  panel.append(facts([
    ['Estimated impressions', perf.impression], ['Popularity', perf.total_score],
    ['Heat', perf.heat], ['First seen', day(basic.duration?.first_seen || row.first_seen)],
    ['Last seen', day(basic.duration?.last_seen || row.last_seen)], ['Active days', basic.duration?.active_days],
    ['Media format', creative.format], ['Dimensions', basic.creative_size],
    ['Duration', creative.video_duration], ['Platform', basic.platform], ['Language', basic.ad_language],
    ['Regions', basic.target_regions], ['Call to action', creative.call_to_action],
    ['Creative ID', row.creative_key]
  ]));
  const src = url(creative.source_url || row.source_url);
  if (src) {
    const link = make('a', 'Open original ↗');
    link.href = src; link.target = '_blank'; link.rel = 'noopener noreferrer'; panel.append(link);
  }
  return panel;
}

function blockNotice(block) {
  if (block?.locked || block?.entitled === false) {
    return make('p', data.public_preview ? 'Public preview · This section requires account access.' :
      'This section is outside your current plan.', 'notice');
  }
  if (!block?.available) return make('p', 'No data reported for this creative.', 'notice');
  return null;
}

function trendPanel(block) {
  const notice = blockNotice(block);
  if (notice) return notice;
  const days = block.data?.days || [];
  if (!days.length) return make('p', 'No daily scores reported.');
  const section = make('section'), table = make('table'), head = table.createTHead().insertRow();
  section.append(make('h2', 'Daily popularity'));
  for (const label of ['Date', 'Popularity']) head.append(make('th', label));
  const body = table.createTBody();
  const max = Math.max(1, ...days.map(d => Number(d.value) || 0));
  for (const item of days) {
    const row = body.insertRow(); row.insertCell().textContent = item.date_str;
    const cell = row.insertCell(), bar = make('span', null, 'bar');
    bar.style.width = Math.max(0, Number(item.value) || 0) / max * 65 + '%';
    cell.append(bar, document.createTextNode(valueText(item.value) || '—'));
  }
  section.append(table);
  return section;
}

function relatedPanel(block) {
  const notice = blockNotice(block);
  if (notice) return notice;
  const section = make('section');
  for (const [field, label] of [['same_material','Same material'],['different_text','Copy variants']]) {
    const rows = block.data?.[field] || [];
    if (!rows.length) continue;
    section.append(make('h3', label+' · '+rows.length));
    for (const ad of rows) {
      const card = make('div', null, 'related');
      const icon = avatar({avatar_url: ad.logo_url}); if (icon) card.append(icon);
      const text = make('div');
      text.append(make('b', ad.brand_name || ad.title || label));
      if (ad.title && ad.brand_name) text.append(make('div', ad.title));
      if (ad.body || ad.message) text.append(make('p', ad.body || ad.message));
      text.append(facts([['Platform', ad.platform], ['Running days', ad.running_days],
        ['Impressions', ad.impression], ['Creative ID', ad.ad_key]]));
      card.append(text); section.append(card);
    }
  }
  if (!section.children.length) section.append(make('p', 'No related ads reported.'));
  return section;
}

async function loadDetail(row) {
  let endpoint, options;
  if (row.detail_ticket) {
    endpoint = 'https://denote.net/api/open/v1/skills/ad-library/detail';
    options = {headers:{Authorization:'Report '+row.detail_ticket}};
  } else if (data.public_preview) {
    endpoint = 'https://denote.net/api/v2/zing/creatives/detail';
    options = {method:'POST', headers:{'Content-Type':'application/json'},
      body:JSON.stringify({app_type:{game:1,tools:2,ecommerce:3}[row.category],
        creative_key:row.creative_key, search_flag:row.search_flag})};
  } else {
    throw Error('Generate a new report to load details for this creative.');
  }
  const res = await fetch(endpoint, {...options, credentials:'omit', redirect:'error', referrerPolicy:'no-referrer'});
  if (res.status === 401) throw Error('Detail access expired or was revoked. Run the search again.');
  if (res.status === 429) throw Error('Request limit reached. Try again shortly.');
  if (!res.ok) throw Error('Could not load creative details.');
  const body = await res.json();
  if (body.data?.creative_key !== row.creative_key || !body.data.basic) throw Error('Creative overview unavailable.');
  return body.data;
}

async function showTab(row, name) {
  activeTab = name;
  const pane = $('#detail-content');
  for (const button of $('#detail-tabs').children) button.setAttribute('aria-pressed', String(button.textContent===name));
  const id = key(row);
  if (!detailCache.has(id)) detailCache.set(id, loadDetail(row).catch(error=>{detailCache.delete(id); throw error}));
  pane.replaceChildren(make('p','Loading creative details…','notice'));
  try {
    const detail = await detailCache.get(id);
    if (activeRow !== row || activeTab !== name) return;
    pane.replaceChildren(name==='Overview' ? overview(row,detail) :
      name==='Data Trend' ? trendPanel(detail.trend) : relatedPanel(detail.related_ads));
  } catch (error) {
    if (activeRow !== row || activeTab !== name) return;
    const retry = make('button','Retry'); retry.onclick=()=>showTab(row,name);
    pane.replaceChildren(make('p',error.message,'notice'),retry);
  }
}

function details(row) {
  activeRow = row;
  $('#detail-preview').replaceChildren(preview(row));
  $('dialog').showModal();
  showTab(row,'Overview');
}
for (const name of ['Overview','Data Trend','Related Ads']) {
  const tab=make('button',name,'tab');tab.onclick=()=>showTab(activeRow,name);$('#detail-tabs').append(tab);
}
function card(r){const box=make('article',null,'card'),head=make('div',null,'head'),identity=make('div',null,'identity'),advertiser=r.advertiser||'Unknown advertiser';identity.append(make('b',advertiser),make('div',names[r.category],'small'));const more=make('button','⋯','more');more.setAttribute('aria-label','Creative details for '+advertiser);more.onclick=()=>details(r);const icon=avatar(r);if(icon)head.append(icon);head.append(identity,more);box.append(head);if(dates(r))box.append(make('div','◷  '+dates(r),'date'));if(r.body||r.title)box.append(make('p',r.body||r.title,'copy'));const media=make('button',null,'media');media.setAttribute('aria-label','View preview for '+advertiser);media.append(preview(r));media.onclick=()=>details(r);box.append(media);const foot=make('div',null,'foot');if(r.title)foot.append(make('b',r.title));box.append(foot);return box}
function render(){columns=Number(getComputedStyle(document.documentElement).getPropertyValue('--columns'));const term=$('#query').value.trim().toLowerCase(),field=$('#field').value;const filtered=rows.filter(r=>{const text=field==='advertiser'?[r.advertiser]:field==='body'?[r.title,r.body]:[r.title,r.body,r.advertiser];return (scope==='all'||scope===r.category)&&text.join(' ').toLowerCase().includes(term)});const lanes=Array.from({length:columns},()=>make('div',null,'column'));filtered.forEach((r,i)=>lanes[i%columns].append(card(r)));$('#board').replaceChildren(...lanes);$('.empty').hidden=filtered.length>0;$('#total').replaceChildren(make('strong',filtered.length),' ads in this view · “'+data.keyword+'”');for(const b of $('.tabs').children)b.setAttribute('aria-pressed',String(b.value===scope));}
const categories=data.groups.map(g=>g.category);if(categories.length>1)categories.unshift('all');for(const c of categories){const b=make('button',names[c]||c,'tab');b.value=c;b.onclick=()=>{scope=c;render()};$('.tabs').append(b)}
$('#query').oninput=render;$('#field').onchange=render;$('#close').onclick=()=>$('dialog').close();$('dialog').onclick=e=>{if(e.target===e.currentTarget)e.currentTarget.close()};$('#stamp').textContent='Page '+data.page+' · '+data.generated;window.addEventListener('resize',()=>{if(columns!==Number(getComputedStyle(document.documentElement).getPropertyValue('--columns')))render()});render();
</script></html>'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--public-preview', action='store_true', help='Use the public overview for legacy snapshots without detail tickets')
    args = parser.parse_args()
    response = json.loads(args.snapshot.read_text(encoding='utf-8'))
    data = response['data']
    snapshot = {name: data[name] for name in ('keyword', 'groups', 'page')}
    snapshot.update(public_preview=args.public_preview, request_id=response['request_id'], generated=date.today().isoformat())
    payload = json.dumps(snapshot, ensure_ascii=False).replace('<', r'\u003c')
    logo = base64.b64encode(Path(__file__).with_name('denote-logo.png').read_bytes()).decode('ascii')
    args.output.write_text(PAGE.replace('__LOGO__', logo).replace('__SNAPSHOT__', payload), encoding='utf-8')


if __name__ == '__main__':
    main()
