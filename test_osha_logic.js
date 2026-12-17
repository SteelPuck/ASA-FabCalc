// Run with node test_osha_logic.js. Exercises the actual reference script with a minimal DOM.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
class Elem{
 constructor(tag=''){this.tag=tag;this.children=[];this.options=[];this.value='';this.textContent='';this.classList={hidden:false,toggle:(n,v)=>this.classList.hidden=v};}
 add(o){this.options.push(o);if(this.options.length===1)this.value=o.value;}
 get selectedOptions(){return this.options.filter(o=>String(o.value)===String(this.value))}
 replaceChildren(){this.children=[];this.options=[];this.value='';}
 append(x){this.children.push(x);}
 setAttribute(n,v){this[n]=v;}
}
const html=fs.readFileSync(__dirname+'/index.html','utf8'),script=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].at(-1)[1];
const elems={};const $=id=>elems[id]??=new Elem(id);
$('codeStandard').value='IBC';$('codeEdition').value='2024';
const ctx=vm.createContext({$,document:{createElement:t=>new Elem(t),createElementNS:(n,t)=>new Elem(t)},Option:function(t,v){this.textContent=t;this.value=String(v)},toolsTab:()=>{}});
vm.runInContext(script,ctx);
function run(x){return vm.runInContext(x,ctx)}
function text(){return $('codeCard').children.map(e=>e.textContent).join(' ')}
function pick(cat,topic){$('codeCategory').value=cat;run('codeOptions()');$('codeTopic').value=$('codeTopic').options.find(o=>o.textContent===topic).value;run('codeRender()')}
function select(code){$('codeStandard').value=code;run('codeSwitch()')}
pick('Handrails','Wall clearance');select('NFPA');assert(text().includes('2¼'));select('OSHA1910');assert(text().includes('2¼'));assert($('codeEditionField').classList.hidden);select('OSHA1926');assert(text().includes('≥3 in'));assert($('codeSource').href.endsWith('1926/1926.1052'));
let count=0;
for(const code of ['OSHA1910','OSHA1926']){
 select(code);
 for(const cat of $('codeCategory').options.map(o=>o.value)){
  $('codeCategory').value=cat;run('codeOptions()');
  for(const opt of $('codeTopic').options){
   $('codeTopic').value=opt.value;run('codeRender()');
   assert(text().includes(opt.textContent));assert(text().includes('Federal OSHA reference preview'));assert(!text().includes('Edition review pending'));assert($('codeSource').href.startsWith('https://www.osha.gov/'));count++;
  }
 }
}
select('OSHA1910');pick('Fixed ladders','Elevator pit ladders');assert(text().includes('4½ in')&&text().includes('6–16½'));assert($('codeSource').href.endsWith('1910/1910.23'));
pick('Fixed ladders','Fall protection');assert(text().includes('Nov. 19, 2018')&&text().includes('Nov. 18, 2036'));assert($('codeSource').href.endsWith('1910/1910.28'));
select('OSHA1926');assert(text().includes('Total climb ≥24 ft'));assert($('codeTopic').selectedOptions[0].textContent==='Fall protection');
pick('Fixed ladders','Cage dimensions');assert(text().includes('27–30 in'));assert($('codeCard').children.some(e=>e.tag==='svg'));
pick('Fixed ladders','Access gates');assert($('codeSource').href.endsWith('1926/1926.502'));select('OSHA1910');assert(text().includes('self-closing'));assert($('codeSource').href.endsWith('1910/1910.29'));
select('IBC');assert(!$('codeEditionField').classList.hidden);assert.equal($('codeEdition').value,'2024');$('codeEdition').value='2021';run('codeRender()');assert(text().includes('Edition review pending'));select('OSHA1910');select('IBC');assert.equal($('codeEdition').value,'2021');
console.log('PASS',count,'OSHA topics, source links, topic retention, edition visibility/restoration, IBC gating');

select('ADA');assert($('codeEditionField').classList.hidden);assert.strictEqual($('codeEdition').value,'ada2010');
let adaCount=0,diagramCount=0;
for(const cat of $('codeCategory').options.map(o=>o.value)){
 $('codeCategory').value=cat;run('codeOptions()');
 for(const opt of $('codeTopic').options){
  $('codeTopic').value=opt.value;run('codeRender()');
  assert(text().includes(opt.textContent));assert(text().includes('2010 ADA Standards'));assert(!text().includes('Edition review pending'));assert(/^https:\/\/www\.access-board\.gov\/ada\/chapter\/ch0[2345]\/$/.test($('codeSource').href));
  if($('codeCard').children.some(e=>e.tag==='svg'))diagramCount++;
  adaCount++;
 }
}
assert.equal(adaCount,32);
pick('Handrails','Height');assert(text().includes('34–38 in'));select('OSHA1910');assert(text().includes('30–38 in'));select('ADA');assert(text().includes('34–38 in'));assert.equal($('codeTopic').selectedOptions[0].textContent,'Height');
pick('Ramps','Slope and rise');assert(text().includes('1:12')&&text().includes('30 in'));
pick('Walking surfaces','Grating openings');assert(text().includes('½ in diameter'));
pick('Stair clearances','Protection below stairs');assert(text().includes('27 in')&&text().includes('80 in'));
select('IBC');assert.equal($('codeEdition').value,'2021');assert(text().includes('Edition review pending'));
console.log('PASS',adaCount,'ADA topics with',diagramCount,'schematics, cross-code topic retention, historical edition restoration and source routing');
