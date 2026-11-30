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
*{box-sizing:border-box}body{margin:0;background:white;color:var(--ink);font:14px/1.45 Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}button,input,select{font:inherit;color:inherit}button,a,input,select{outline-offset:3px}button{cursor:pointer}button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid #138653}button{background:white;border:1px solid var(--line);border-radius:6px}button:hover{background:#f3f6f4}a{color:#148354}.app{padding:20px 24px}header{display:flex;align-items:center;gap:18px;flex-wrap:wrap}.tabs{display:flex;gap:2px;padding:4px;background:#f3f3f4;border-radius:9px}.tab{border:0;background:transparent;padding:6px 12px;white-space:nowrap}.tab[aria-pressed=true]{color:#198452;background:white;box-shadow:0 1px 3px #0001}.summary{display:flex;gap:8px;align-items:baseline;color:var(--muted);margin:20px 0 14px;flex-wrap:wrap}.summary strong{color:#198452}.stamp{margin-left:auto;font-size:12px}.board{display:grid;grid-template-columns:repeat(var(--columns),minmax(0,1fr));gap:12px;align-items:start}.column{display:grid;gap:12px}.card{border:1px solid var(--line);border-radius:9px;overflow:hidden;background:white}.card:hover{border-color:#becdc4;box-shadow:0 3px 12px #182b2010}.head{padding:10px;display:flex;align-items:center;gap:8px}.avatar{flex:none;width:32px;height:32px;display:grid;place-items:center;border-radius:50%;color:#22724b;background:#e3f3e9;font-weight:700}.identity{min-width:0}.identity b,.foot b{display:block;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}.small{font-size:11px;color:var(--muted)}.more{margin-left:auto;padding:1px 7px}.date{font-size:11px;color:var(--muted);padding:0 10px 9px;border-bottom:1px solid #eef0ef}.copy{margin:9px 10px;font-size:12px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;overflow-wrap:anywhere}.media{width:100%;display:block;border:0;border-radius:0;padding:0;background:#f3f4f3;color:var(--muted)}.media img{display:block;width:100%;max-height:370px;object-fit:contain;margin:auto}.fallback{display:grid;place-items:center;min-height:85px;font-size:12px}.foot{padding:8px 9px 9px}.foot b{font-size:12px}.empty{text-align:center;padding:55px 10px;color:var(--muted)}.brand{display:flex;align-items:center;gap:10px;margin-right:12px;color:#18a769;font-size:23px;font-weight:750;letter-spacing:-.7px}.brand img{width:36px;height:36px}.avatar{object-fit:cover;background:#f4f6f5}.app{max-width:2100px;margin:auto}@media(max-width:1550px){:root{--columns:4}}@media(max-width:1150px){:root{--columns:3}}@media(max-width:850px){:root{--columns:2}.app{padding:14px}}@media(max-width:540px){:root{--columns:1}header{gap:8px}.brand{font-size:20px}.tabs{max-width:100%;overflow:auto}.tab{padding:5px 8px}}

dialog{color-scheme:dark;color:#f1f2f7;background:#242637;border:0;border-radius:16px;width:min(1200px,96vw);max-width:100vw;padding:0;max-height:94dvh;overflow:auto;box-shadow:0 24px 100px #11142566}
dialog::backdrop{background:#11142588}
body:has(dialog[open]){overflow:hidden}
dialog button{background:#292d40;border:1px solid #464a60;color:inherit}
dialog button:hover{background:#393e54}
dialog button:disabled{opacity:.35;cursor:default}
.dialoghead{display:flex;align-items:center;gap:10px;background:#202231;border-bottom:1px solid #414457;padding:10px 20px;position:sticky;top:0;z-index:2}
.dialoghead button{width:34px;height:32px;font-size:20px;line-height:1}
#position{font-size:13px;font-variant-numeric:tabular-nums}
#close{margin-left:auto}
.detail{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr)}
#detail-preview,.analysis{min-width:0;padding:24px;overflow:auto;height:min(76dvh,780px)}
#detail-preview{background:#2e3144}
.format{display:inline-block;background:#191c2a;border-radius:7px;padding:5px 10px;color:#e2e4ee;font-size:12px;text-transform:capitalize}
.creative-post{max-width:360px;margin:20px auto 0;background:#222435;border:1px solid #373a4e;border-radius:12px;overflow:hidden}
.byline{display:flex;align-items:center;gap:9px;padding:12px 14px 4px}
.creative-post .date{color:#bbc0ce;border:0;padding:6px 14px}
.post-copy,.post-title{margin:0;padding:8px 14px 12px;overflow-wrap:anywhere;white-space:pre-wrap}
.post-title{display:block;border-top:1px solid #404357}
.post-media{background:#10111b}
.post-media img,.post-media video{width:100%;max-height:47dvh;display:block;object-fit:contain}
#detail-tabs{display:flex;gap:4px;background:#141728;border-radius:8px;padding:4px;position:sticky;top:0;z-index:1}
#detail-tabs button{flex:1;border:0;background:transparent;color:#d4d7e2;font-weight:550;padding:8px 4px}
#detail-tabs button[aria-pressed=true]{background:#303548;color:#83d6a9}
#detail-content{padding-top:16px}
.metrics,.panel,.notice{border:1px solid #424558;border-radius:10px;margin:0 0 14px;padding:16px}
.metrics{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;background:#292c3e}
.metrics small,.facts dt{color:#b8bdcb}
.metrics strong{display:block;font-size:clamp(18px,2.3vw,28px);letter-spacing:-.04em;font-variant-numeric:tabular-nums}
.panel h3{margin:0 0 14px;font-size:16px}
.facts{display:grid;grid-template-columns:minmax(96px,.8fr) minmax(0,1.4fr);gap:12px;margin:0}
.facts dd{margin:0;overflow-wrap:anywhere}
dialog a{color:#86dbb1}.notice{color:#c0c6d4;background:#2a2d40}
.tablewrap{overflow:auto}dialog table{width:100%;border-collapse:collapse;font-size:13px}dialog td,dialog th{padding:9px 8px;border-bottom:1px solid #414457;text-align:left;vertical-align:top}dialog th{color:#b8bdcb;font-weight:500;background:#2e3144}
.plot{display:block;width:100%;height:130px;color:#79d4a4;border-bottom:1px solid #474b60;background:repeating-linear-gradient(to top,transparent 0 31px,#3a3e50 32px)}
.axis{display:flex;justify-content:space-between;color:#b8bdcb;font-size:11px;margin-top:5px}
@media(max-width:760px){dialog{width:98vw}.detail{display:block}#detail-preview,.analysis{height:auto;overflow:visible;padding:16px}.creative-post{max-width:300px;margin-top:12px}.post-media img,.post-media video{max-height:34dvh}#detail-tabs{top:53px}.dialoghead{padding:10px 16px}.metrics,.panel{padding:12px}.post-copy{max-height:7em;overflow:auto}}
.notice p{margin:0 0 12px}.notice .workspace-link{display:inline-block;background:#86dbb1;color:#142d22;border-radius:6px;padding:7px 12px;text-decoration:none;font-weight:600}.notice .workspace-link:hover{background:#a4edc9}
.brand{text-decoration:none}.brand:hover{color:#107e4e}
.report-filter{display:flex;align-items:center;gap:10px;width:min(100%,510px);min-height:42px;border:1px solid #cfd6d2;background:#fafbfA;border-radius:10px;padding:0 10px 0 15px}
.report-filter:focus-within{border-color:#219961;box-shadow:0 0 0 3px #16995c16;background:white}
.lens{width:13px;height:13px;border:1.6px solid #63736a;border-radius:50%;position:relative;flex:none}
.lens::after{content:'';position:absolute;right:-5px;bottom:-3px;width:6px;height:1.6px;transform:rotate(45deg);background:#63736a}
.report-filter input{flex:1;width:0;min-width:0;border:0;background:transparent;padding:10px 2px;outline:none}
.report-filter input::-webkit-search-cancel-button{display:none}
.report-filter select{border:0;border-left:1px solid #d8dfdb;padding:5px 3px 5px 10px;background:transparent;color:#45564c;font-size:13px}
#clear-filter{border:0;background:transparent;font-size:18px;color:#59685e}
@media(max-width:650px){.report-filter{width:100%}header{gap:12px}}
</style>
<main class="app"><header><a class="brand" href="https://denote.net/" target="_blank" rel="noopener noreferrer" aria-label="Denote homepage"><img src="data:image/png;base64,__LOGO__" alt="">Denote</a>
<div class="report-filter" role="search" aria-label="Filter ads in this report">
<span class="lens" aria-hidden="true"></span>
<input id="query" type="search" placeholder="Filter ads in this report" aria-label="Filter ads in this report">
<button type="button" id="clear-filter" aria-label="Clear filter" hidden>×</button>
<select id="field" aria-label="Filter by field"><option value="all">All fields</option><option value="advertiser">Advertiser</option><option value="body">Ad copy</option></select>
</div></header><div class="summary" aria-live="polite"><span id="total"></span><span class="stamp" id="stamp"></span></div><div class="board" id="board"></div><p class="empty" hidden>No creatives match this view.</p></main>
<dialog aria-label="Creative details"><div class="dialoghead"><button id="prev" aria-label="Previous ad">‹</button><span id="position"></span><button id="next" aria-label="Next ad">›</button><button id="close" aria-label="Close details">×</button></div><div class="detail"><div id="detail-preview"></div><div class="analysis"><nav class="tabs" id="detail-tabs" aria-label="Creative detail sections"></nav><div id="detail-content" aria-live="polite"></div></div></div></dialog>
<script type="application/json" id="snapshot">__SNAPSHOT__</script>
<script>
'use strict';
const data=JSON.parse(document.getElementById('snapshot').textContent);
const names={game:'Game',tools:'Tool',ecommerce:'eCom',all:'All'};
const rows=data.groups.flatMap(g=>g.items.map(r=>({...r,category:g.category})));
const $=s=>document.querySelector(s);
const make=(tag,text,cls)=>{const node=document.createElement(tag);if(text!=null)node.textContent=text;if(cls)node.className=cls;return node};
const key=r=>r.category+'|'+r.creative_key;
let columns=0;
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

function panel(title, content) {
  const box=make('section',null,'panel');
  box.append(make('h3',title),content);
  return box;
}
function showCreative(row,basic={}) {
  const c=basic.creative || {}, post=make('article',null,'creative-post');
  const brand=make('div',null,'byline'), icon=avatar(row);
  if(icon) brand.append(icon);
  brand.append(make('strong',basic.advertiser?.name || row.advertiser || 'Unknown advertiser'));
  post.append(brand,make('div',dates(row),'date'));
  const copy=c.body || c.message || row.body;
  if(copy) post.append(make('p',copy,'post-copy'));
  const frame=make('div',null,'post-media'), video=url(c.video_url);
  if(video){
    const player=make('video'); player.controls=true;player.playsInline=true;player.preload='metadata';
    player.poster=url(row.preview_url);player.onerror=()=>player.replaceWith(preview(row));player.src=video;frame.append(player);
  }else frame.append(preview(row));
  post.append(frame);
  const title=c.title || row.title, src=url(c.source_url || row.source_url);
  if(title || src){
    const footer=make(src?'a':'strong',title || 'Open original ↗','post-title');
    if(src){footer.href=src;footer.target='_blank';footer.rel='noopener noreferrer'}
    post.append(footer);
  }
  const tag=[basic.platform,c.format].map(valueText).filter(Boolean).join(' · ') || names[row.category];
  $('#detail-preview').replaceChildren(make('span',tag,'format'),post);
}
function overview(row, detail) {
  const basic=detail.basic, creative=basic.creative || {}, brand=basic.brand || {};
  const perf=detail.performance || {}, duration=basic.duration || {};
  const section=make('section'), metrics=make('div',null,'metrics');
  for(const [label,value] of [['Heat',perf.heat],['Impressions',perf.impression],['Active days',duration.active_days]]){
    const item=make('div');item.append(make('small',label),make('strong',valueText(value)||'—'));metrics.append(item);
  }
  section.append(metrics,panel('Ad Details',facts([
    ['Platform',basic.platform],['Ad language',basic.ad_language],['Target regions',basic.target_regions],
    ['Creative format',creative.format],['Creative size',basic.creative_size],['Video length',creative.video_duration],
    ['Ad account',basic.ad_account],['Page ID',basic.page_id],['Run dates',dates(row)],
    ['Popularity',perf.total_score],['Call to action',creative.call_to_action],['Creative ID',row.creative_key]
  ])),panel('Brand Details',facts([['Brand',brand.name || row.advertiser],['Company',brand.company || brand.app_developer],
    ['App category',brand.game_type_display || basic.category_tag_display]])));
  return section;
}

function workspaceNotice(message) {
  const box=make('div',null,'notice');
  const link=make('a','Open Denote workspace ↗','workspace-link');
  link.href='https://denote.net/workspace/ad-library';
  link.target='_blank';
  link.rel='noopener noreferrer';
  box.append(make('p',message),link);
  return box;
}
function blockNotice(block) {
  if (block?.locked || block?.entitled === false) {
    return workspaceNotice(data.public_preview && !activeRow?.detail_ticket ? 'This public preview uses anonymous access. Open the workspace with your Denote account.' :
      'Your current plan does not include this section.');
  }
  if (!block?.available) return workspaceNotice('No data was returned for this creative.');
  return null;
}

function trendPanel(block) {
  const notice = blockNotice(block);
  if (notice) return notice;
  const days = block.data?.days || [];
  if (!days.length) return workspaceNotice('No daily scores reported.');
  const section=make('section'), chart=make('div');
  const points=days.filter(d=>d.value!=null && Number.isFinite(Number(d.value))).slice().sort((a,b)=>String(a.date_str).localeCompare(String(b.date_str)));
  if(!points.length) return workspaceNotice('No daily scores reported.');
  const max=Math.max(1,...points.map(d=>Number(d.value)));
  const ns='http://www.w3.org/2000/svg', svg=document.createElementNS(ns,'svg');
  svg.setAttribute('viewBox','0 0 500 130');svg.setAttribute('preserveAspectRatio','none');svg.classList.add('plot');svg.setAttribute('aria-label','Daily popularity');
  const line=document.createElementNS(ns,'polyline');
  const coords=points.map((d,i)=>[points.length===1?250:4+i*492/(points.length-1),124-118*d.value/max]);
  line.setAttribute('points',coords.map(p=>p.join(',')).join(' '));line.setAttribute('stroke','currentColor');line.setAttribute('stroke-width','2');line.setAttribute('fill','none');svg.append(line);
  coords.forEach(([x,y],i)=>{const dot=document.createElementNS(ns,'circle');dot.setAttribute('cx',x);dot.setAttribute('cy',y);dot.setAttribute('r',3);dot.setAttribute('fill','currentColor');const label=document.createElementNS(ns,'title');label.textContent=points[i].date_str+' · '+points[i].value;dot.append(label);svg.append(dot)});
  const axis=make('div',null,'axis');axis.append(make('span',points[0].date_str),make('span',points.at(-1).date_str));
  chart.append(svg,axis);
  section.append(panel('Daily popularity',chart),panel('Historical Data',dataTable(['Date','Popularity'],points.slice().reverse().map(d=>[d.date_str,d.value]))));
  return section;
}
function dataTable(labels,rows){
  const wrap=make('div',null,'tablewrap'),table=make('table'),head=table.createTHead().insertRow();
  labels.forEach(label=>head.append(make('th',label)));
  const body=table.createTBody();
  for(const cells of rows){const tr=body.insertRow();cells.forEach(v=>{tr.insertCell().textContent=valueText(v)||'—'})}
  wrap.append(table);return wrap;
}
function relatedPanel(block) {
  const notice=blockNotice(block);if(notice)return notice;
  const section=make('section'),same=block.data?.same_material || [],variants=block.data?.different_text || [];
  if(!same.length && !variants.length) return workspaceNotice('No related ads were returned for this creative.');
  section.append(panel('Same Material Other Advertisers',same.length?dataTable(
    ['Advertiser','Impressions','Network','Ad text','Days'],same.map(ad=>[ad.brand_name,ad.impression,ad.platform,ad.body||ad.message,ad.running_days])):make('p','No related advertisers reported.')),
    panel('Different Text Ads',variants.length?dataTable(['Headline','Ad text'],variants.map(ad=>[ad.title,ad.body||ad.message])):make('p','No text variants reported.')));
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
    if (!$('#detail-preview').dataset.loaded) {
      showCreative(row,detail.basic);
      $('#detail-preview').dataset.loaded='1';
    }
    pane.replaceChildren(name==='Overview' ? overview(row,detail) :
      name==='Data Trend' ? trendPanel(detail.trend) : relatedPanel(detail.related_ads));
  } catch (error) {
    if (activeRow !== row || activeTab !== name) return;
    const retry = make('button','Retry'); retry.onclick=()=>showTab(row,name);
    pane.replaceChildren(workspaceNotice(error.message),retry);
  }
}

function details(row) {
  activeRow = row;
  delete $('#detail-preview').dataset.loaded;
  showCreative(row);
  const index=visibleRows.indexOf(row);
  $('#position').textContent=(index+1)+' / '+visibleRows.length;
  $('#prev').disabled=index<=0;$('#next').disabled=index>=visibleRows.length-1;
  $('#prev').onclick=()=>details(visibleRows[index-1]);$('#next').onclick=()=>details(visibleRows[index+1]);
  const dialog=$('dialog');
  if(!dialog.open) dialog.showModal();
  dialog.scrollTop=0;$('.analysis').scrollTop=0;$('#detail-preview').scrollTop=0;
  showTab(row,'Overview');
}
for (const name of ['Overview','Data Trend','Related Ads']) {
  const tab=make('button',name,'tab');tab.onclick=()=>showTab(activeRow,name);$('#detail-tabs').append(tab);
}
function card(r){const box=make('article',null,'card'),head=make('div',null,'head'),identity=make('div',null,'identity'),advertiser=r.advertiser||'Unknown advertiser';identity.append(make('b',advertiser),make('div',names[r.category],'small'));const more=make('button','⋯','more');more.setAttribute('aria-label','Creative details for '+advertiser);more.onclick=()=>details(r);const icon=avatar(r);if(icon)head.append(icon);head.append(identity,more);box.append(head);if(dates(r))box.append(make('div','◷  '+dates(r),'date'));if(r.body||r.title)box.append(make('p',r.body||r.title,'copy'));const media=make('button',null,'media');media.setAttribute('aria-label','View preview for '+advertiser);media.append(preview(r));media.onclick=()=>details(r);box.append(media);const foot=make('div',null,'foot');if(r.title)foot.append(make('b',r.title));box.append(foot);return box}
let visibleRows=[];
function render(){
  columns=Number(getComputedStyle(document.documentElement).getPropertyValue('--columns'));
  const query=$('#query').value.trim().toLowerCase(),field=$('#field').value;
  visibleRows=rows.filter(row=>{
    const fields=field==='advertiser'?[row.advertiser]:field==='body'?[row.title,row.body]:[row.advertiser,row.title,row.body];
    return fields.some(value=>String(value ?? '').toLowerCase().includes(query));
  });
  const lanes=Array.from({length:columns},()=>make('div',null,'column'));
  visibleRows.forEach((row,i)=>lanes[i%columns].append(card(row)));
  $('#board').replaceChildren(...lanes);
  $('.empty').hidden=visibleRows.length>0;
  $('#clear-filter').hidden=!$('#query').value;
  const count=query?visibleRows.length+' / '+rows.length:rows.length;
  $('#total').replaceChildren(make('strong',count),' ads · “'+data.keyword+'”');
}
$('#clear-filter').onclick=()=>{$('#query').value='';render();$('#query').focus()};
$('dialog').addEventListener('close',()=>{activeRow=null;$('#detail-preview').replaceChildren()});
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
