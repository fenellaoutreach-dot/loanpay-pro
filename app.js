// French-market currency defaults, before any calculator initialization.
if(typeof document!=='undefined')document.addEventListener('DOMContentLoaded',()=>{for(const select of document.querySelectorAll('select#currency,select[name="currency"]')){const eur=[...select.options].find(o=>o.value==='EUR');if(eur){for(const option of select.options)option.defaultSelected=option===eur;select.value='EUR';}}});
function payment(P,r,n){return r===0?P/n:P*r/(-Math.expm1(-n*Math.log1p(r)))}
function schedule(P,r,n,extra=0){let m=payment(P,r,n),bal=P,rows=[],interest=0;for(let i=1;i<=n&&bal>1e-7;i++){let intr=bal*r,paid=Math.min(m+extra,bal+intr),prin=paid-intr;bal=Math.max(0,bal-prin);interest+=intr;rows.push([i,paid,prin,intr,bal]);}return{monthly:m,total:P+interest,interest,rows}}
if(typeof module!=='undefined')module.exports={payment,schedule};
if(typeof document!=='undefined')document.addEventListener('DOMContentLoaded',()=>{const form=document.querySelector('form[data-mode]');if(!form)return;const mode=form.dataset.mode;let rows=[];const get=id=>Number(document.getElementById(id)?.value||0);const out=document.getElementById('output');const err=document.getElementById('error');const fmt=(x)=>{const currency=document.getElementById('currency').value;return new Intl.NumberFormat('fr-FR',{style:'currency',currency,maximumFractionDigits:2}).format(x)};const stat=(label,value)=>`<div class="stat"><span>${label}</span><strong>${value}</strong></div>`;const calc=()=>{err.textContent='';try{if(!form.checkValidity())throw Error('Saisissez des valeurs valides dans tous les champs.');let P=get('amount'),r=get('rate')/1200,n=get('months');if(mode==='mortgage'||mode==='car')P-=get('down')+get('trade');if(P<=0||P>1e9||!Number.isInteger(n)||n<1||n>600||r<0||r>1/12)throw Error('Saisissez un montant financé positif, une durée de 1 à 600 mois et un taux compris entre 0 et 100 %.');let a=schedule(P,r,n);rows=a.rows;let label='Mensualité estimée',big=fmt(a.monthly),s=stat('Montant financé',fmt(P))+stat('Intérêts totaux',fmt(a.interest))+stat('Total remboursé',fmt(a.total));if(mode==='extra'){let extra=get('extra'),b=schedule(P,r,n,extra);label='Économie d’intérêts estimée';big=fmt(Math.max(0,a.interest-b.interest));s=stat('Nouvelle mensualité régulière',fmt(a.monthly+extra))+stat('Mois économisés',String(a.rows.length-b.rows.length))+stat('Nouveaux intérêts totaux',fmt(b.interest))+stat('Nouvelle durée de remboursement',b.rows.length+' mois');a=b;rows=b.rows;}if(mode==='compare'){let n2=get('months2'),r2=get('rate2')/1200;if(!Number.isInteger(n2)||n2<1||n2>600||r2<0||r2>1/12)throw Error('Saisissez une durée et un taux valides pour l’offre B.');let b=schedule(P,r2,n2);label='Écart de remboursement total';big=fmt(Math.abs(a.total-b.total));s=stat('Mensualité de l’offre A',fmt(a.monthly))+stat('Mensualité de l’offre B',fmt(b.monthly))+stat('Total remboursé offre A',fmt(a.total))+stat('Total remboursé offre B',fmt(b.total))+stat('Remboursement total le plus faible',Math.abs(a.total-b.total)<.005?'Identique':a.total<b.total?'Offre A':'Offre B');rows=[];}let percent=100*P/a.total;out.innerHTML=`<div class="resultlabel">${label}</div><div class="big">${big}</div>${s}${mode==='compare'?'':`<div class="breakdown"><div class="donut" style="--share:${percent}%" role="img" aria-label="Capital ${percent.toFixed(1)} pour cent"><b>${percent.toFixed(0)}%</b></div><div class="legend"><span><i class="key"></i>Capital · ${percent.toFixed(1)}%</span><span><i class="key interest-key"></i>Intérêts · ${(100-percent).toFixed(1)}%</span></div></div>`}`;if(rows.length){const points=[[0,P],...rows.map(r=>[r[0],r[4]])].map(([i,b])=>`${(i/rows.length*320).toFixed(2)},${(8+(1-b/P)*80).toFixed(2)}`);const line=points.join(' ');out.insertAdjacentHTML('beforeend',`<div class="balance-chart"><div class="balance-caption"><span>Solde restant au fil du temps</span><span>${rows.length} mois</span></div><svg viewBox="0 0 320 100" role="img" aria-label="Le solde du prêt passe de ${fmt(P)} à zéro sur ${rows.length} mois" preserveAspectRatio="none"><defs><linearGradient id="balance-fill" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#bca8ff" stop-opacity=".45"/><stop offset="1" stop-color="#bca8ff" stop-opacity="0"/></linearGradient></defs><path d="M0 8H320M0 48H320M0 88H320" stroke="#ffffff24" stroke-dasharray="4 5"/><polygon points="0,100 ${line} 320,100" fill="url(#balance-fill)"/><polyline points="${line}" fill="none" stroke="#dafaac" stroke-width="2.5" vector-effect="non-scaling-stroke" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="balance-caption"><span>Début</span><span>Remboursé</span></div></div>`);}const tbody=document.querySelector('tbody');if(tbody)tbody.innerHTML=rows.map(row=>'<tr>'+row.map((v,i)=>'<td>'+(i===0?v:fmt(v))+'</td>').join('')+'</tr>').join('');const dl=document.getElementById('download');if(dl)dl.disabled=!rows.length;}catch(e){err.textContent=e.message;out.textContent='Saisissez des valeurs valides pour afficher une estimation.';rows=[];const tbody=document.querySelector('tbody');if(tbody)tbody.innerHTML='';const dl=document.getElementById('download');if(dl)dl.disabled=true;}};form.addEventListener('submit',e=>{e.preventDefault();calc()});form.addEventListener('input',calc);document.getElementById('download')?.addEventListener('click',()=>{if(!rows.length)return;let csv='Mois,Paiement,Capital,Intérêts,Solde restant\n'+rows.map(r=>r.map((v,i)=>i?v.toFixed(2):v).join(',')).join('\n');let u=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));let a=document.createElement('a');a.href=u;a.download='loanpay-repayment-schedule.csv';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)});calc();});
if(typeof document!=='undefined')document.addEventListener('DOMContentLoaded',()=>{const btn=document.getElementById('copy-wallet');if(!btn)return;const input=document.getElementById('wallet-address'),status=document.getElementById('copy-status');btn.addEventListener('click',async()=>{try{if(!navigator.clipboard)throw Error();await navigator.clipboard.writeText(input.value);status.textContent='Adresse copiée. Vérifiez-la avant l’envoi.';}catch(e){input.focus();input.select();status.textContent='Adresse sélectionnée. Copiez-la manuellement.';}});});
if(typeof document!=='undefined')document.addEventListener('DOMContentLoaded',()=>{const root=document.documentElement,btn=document.querySelector('.theme-toggle');function setTheme(t){root.dataset.theme=t;if(btn){btn.textContent=t==='dark'?'☀':'☾';btn.setAttribute('aria-label',t==='dark'?'Activer le mode clair':'Activer le mode sombre');}try{localStorage.setItem('loanpay-theme-corporate',t)}catch{}}let t='light';try{t=localStorage.getItem('loanpay-theme-corporate')||'light'}catch{}setTheme(t==='dark'?'dark':'light');btn?.addEventListener('click',()=>setTheme(root.dataset.theme==='dark'?'light':'dark'));const f=document.querySelector('form[data-mode]');if(!f)return;for(const [id,max,step] of [['rate',30,.1],['months',360,1]]){const input=document.getElementById(id);if(!input)continue;const slider=document.createElement('input');slider.type='range';slider.min=input.min;slider.max=max;slider.step=step;slider.value=input.value;slider.setAttribute('aria-label',id==='rate'?'Ajuster le taux d’intérêt annuel':'Ajuster la durée du prêt en mois');input.after(slider);slider.addEventListener('input',()=>{input.value=slider.value;input.dispatchEvent(new Event('input',{bubbles:true}));});input.addEventListener('input',()=>{slider.value=input.value;});}});

/* LoanPay structured data: preserve editorial markup; complete the graph using real navigation and canonical URLs. */
if(typeof document!=='undefined')document.addEventListener('DOMContentLoaded',()=>{
  const root='https://loanpay.pro/';
  const canonical=document.querySelector('link[rel="canonical"]')?.href;
  const heading=document.querySelector('h1')?.textContent.trim().replace(/\s+/g,' ');
  if(!canonical||!canonical.startsWith(root)||!heading)return;
  const path=new URL(canonical).pathname;
  const nodes=[];
  for(const script of document.querySelectorAll('script[type="application/ld+json"]')){
    try{const data=JSON.parse(script.textContent);nodes.push(...(data['@graph']|| (Array.isArray(data)?data:[data])));}catch(e){console.warn('Invalid existing JSON-LD',e);}
  }
  const has=type=>nodes.some(n=>[n['@type']].flat().includes(type));
  const categories={'/personal-finance/':'Finances personnelles','/banking/':'Banques','/payments/':'Paiements','/lending/':'Prêts et crédit','/investing/':'Investissements','/crypto/':'Crypto et DeFi','/insurance/':'Assurances','/business/':'Comptabilité et fiscalité','/compliance/':'Conformité','/real-estate/':'Immobilier','/guides/':'Guides financiers'};
  const isCollection=Object.hasOwn(categories,path);
  const graph=[];
  const isHome=path==='/';
  const desc=document.querySelector('meta[name="description"]')?.content;
  const pageType=isCollection?'CollectionPage':path==='/about/'?'AboutPage':path==='/contact/'?'ContactPage':'WebPage';
  const page={'@type':pageType,'@id':canonical+'#webpage',url:canonical,name:heading,inLanguage:'fr',isPartOf:{'@id':root+'#website'},publisher:{'@id':root+'#organization'}};
  if(desc)page.description=desc;
  if(!isHome){
    const trail=[{name:'Accueil',item:root}];
    let parent=null;
    if(path.startsWith('/guides/')&&path!='/guides/')parent='/guides/';
    else if(!isCollection){
      const crumb=document.querySelector('a.crumb[href]');
      const active=document.querySelector('.ws-sidebar .side-link.active[href]');
      for(const a of [crumb,active]){
        if(!a)continue;
        const p=new URL(a.getAttribute('href'),root).pathname;
        if(p!==path&&Object.hasOwn(categories,p)){parent=p;break;}
      }
    }
    if(parent)trail.push({name:categories[parent],item:new URL(parent,root).href});
    trail.push({name:heading,item:canonical});
    const crumbs={'@type':'BreadcrumbList','@id':canonical+'#breadcrumb',itemListElement:trail.map((x,i)=>({'@type':'ListItem',position:i+1,...x}))};
    if(!has('BreadcrumbList')){
      page.breadcrumb={'@id':crumbs['@id']};
      graph.push(crumbs);
    }
    if(!has('WebPage')&&!has('CollectionPage')&&!has('AboutPage')&&!has('ContactPage'))graph.push(page);
    // Calculators use WebPage and BreadcrumbList; no invented software reviews or ratings.
  }
  if(graph.length){const script=document.createElement('script');script.type='application/ld+json';script.id='loanpay-generated-schema';script.textContent=JSON.stringify({'@context':'https://schema.org','@graph':graph});document.head.append(script);}
});
