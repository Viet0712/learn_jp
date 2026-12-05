const fs=require('fs'),vm=require('vm'),assert=require('assert');
const elements=new Map();
function el(id){if(!elements.has(id))elements.set(id,{value:'',innerHTML:'',textContent:'',dataset:{},classList:{toggle(){}},replaceChildren(...opts){this.value=opts[0]?.value??''},click(){this.onclick?.()},files:[]});return elements.get(id)}
const saved={};const context={console,document:{getElementById:el,documentElement:{},body:{classList:{toggle(){}}},querySelectorAll(){return []},addEventListener(){}},Option:function(label,value){this.value=value},localStorage:{getItem(k){return saved[k]??null},setItem(k,v){saved[k]=v}},fetch:()=>new Promise(()=>{}),setTimeout,Blob,URL,confirm:()=>true};
vm.createContext(context);
vm.runInContext(fs.readFileSync('audio.js','utf8')+'\n'+fs.readFileSync('daily.js','utf8')+'\n'+fs.readFileSync('app.js','utf8'),context);
context.fixture=JSON.parse(fs.readFileSync('data/N5.json','utf8'));
context.assert=assert;
vm.runInContext(`
load(fixture);
assert.equal(cfg.mode,'daily');assert.equal(t('daily'),'Bài học hằng ngày');
assert.equal(dailyLessons().length,25);
for(const l of dailyLessons()){renderDaily(l.id);assert($('exercise').innerHTML.includes('role="tablist"'));assert(!$('exercise').innerHTML.includes('data-dialogue'));assert(!$('exercise').innerHTML.includes('data-daily-page'));assert.equal(($('exercise').innerHTML.match(/class="lesson-item"/g)||[]).length,l.items.filter(i=>i.category==='vocabulary').length);renderDaily(l.id,'listening');assert($('exercise').innerHTML.includes('data-dialogue'));renderDaily(l.id,'kanji');assert($('exercise').innerHTML.includes('kanji-card'));assert(l.kanji.length===4);startDailyPractice(l,'kanji');assert(session.length===8);startDailyPractice(l);assert.equal(session.length,l.items.length+8);assert(l.items.filter(i=>i.category==='vocabulary').length>=32);for(const item of l.items)assert(session.some(q=>q.item.id===item.id));assert.equal(l.reference.lesson,l.lessonNumber);assert($('exercise').innerHTML.includes('audioRate'));}
cfg.dailyPath='library';
const lessons=dailyLessons();
assert.equal(lessons.flatMap(l=>l.items).length,fixture.items.length);
assert.equal(new Set(lessons.flatMap(l=>l.items.map(i=>i.id))).size,fixture.items.length);
for(const lesson of lessons){
 assert(lesson.items.length<=10);assert(lesson.items.every(i=>i.category===lesson.category));
 renderDaily(lesson.id);assert($('exercise').innerHTML.includes(lesson.id));
 startDailyPractice(lesson);assert(session.length>0&&session.length<=30);
 for(const q of session){assert(isCorrect(q,q.answers[0]));record(q,true);}
 pos=session.length;render();assert($('exercise').innerHTML.includes('finishDaily'));
 finishDaily();assert(dailyProgress[lesson.id].completedAt>0);
}
assert.equal(Object.keys(dailyProgress).length,lessons.length);
const backup={schemaVersion:1,records:progress,dailyLessons:dailyProgress};
progress={};dailyProgress={};importProgress(backup);
assert.equal(Object.keys(dailyProgress).length,lessons.length);
assert.throws(()=>importProgress({schemaVersion:1,records:{},dailyLessons:{bad:{completedAt:'bad'}}}));
assert(Object.keys(progress).length>0);
cfg.lang='en';localize();start();assert.equal(t('daily'),'Daily lessons');assert($('exercise').innerHTML.includes('Study material'));
cfg.mode='quiz';start();assert(session.length===30);assert.equal($('category').disabled,false);
cfg.mode='daily';cfg.level='absent';start();assert($('exercise').innerHTML.includes('No content'));
speakJapanese('ねこ');assert($('audioStatus').textContent.includes('unavailable'));
const spoken=[];let voices=[{lang:'ja-JP',name:'Test'}];
globalThis.SpeechSynthesisUtterance=function(text){this.text=text};
globalThis.speechSynthesis={getVoices:()=>voices,cancel(){},speak(u){spoken.push(u)}};
speakJapanese(['ねこ','いぬ']);assert.equal(spoken.length,1);assert.equal(spoken[0].lang,'ja-JP');spoken[0].onend();assert.equal(spoken.length,2);stopAudio();spoken[1].onend();assert.equal(spoken.length,2);
voices=[{lang:'en-US'}];speakJapanese('ねこ');assert($('audioStatus').textContent.includes('No Japanese voice'));assert.equal(spoken.length,2);
assert(audioButton('<script>').includes('&lt;script&gt;'));
const invalidKanji=JSON.parse(JSON.stringify(fixture));invalidKanji.courseLessons[0].kanji[0].exampleIds=['missing'];assert.throws(()=>load(invalidKanji));
const bad=JSON.parse(JSON.stringify(fixture));bad.courseLessons[0].itemIds=['missing'];assert.throws(()=>load(bad));
console.log('Passed: '+lessons.length+' lessons, all dataset items, practice, completion, backup restore, invalid import, English and quiz mode.');
`,context);

async function checkLevels(){
 const run=code=>vm.runInContext(code,context);
 const pending=[];
 context.fetch=url=>new Promise(resolve=>pending.push({url,resolve}));
 const respond=(n,body,ok=true)=>pending[n].resolve({ok,status:ok?200:404,json:async()=>body});
 const n4=JSON.parse(JSON.stringify(context.fixture));
 n4.items=n4.items.slice(0,2).map((i,n)=>({...i,id:'n4-test-'+n,level:'N4'}));
 delete n4.courseLessons;
 run('cfg.level="N5"');
 const catalog=run('loadDefault()');
 assert.equal(pending[0].url,'./data-manifest.json');
 respond(0,['N5.json','N4.json']);
 await new Promise(resolve=>setImmediate(resolve));
 assert.equal(pending[1].url,'./data/N5.json');respond(1,context.fixture);await catalog;
 assert.equal(run('levelFiles.length'),2);
 assert.equal(run('cfg.level'),'N5');
 const old=run('loadLevel("N4.json")');
 assert.equal(run('data'),null);assert.equal(run('session.length'),0);
 const latest=run('loadLevel("N5.json")');
 respond(3,context.fixture);await latest;respond(2,n4);await old;
 assert.equal(run('cfg.level'),'N5');assert.equal(run('data.items.length'),context.fixture.items.length);
 const change=run('loadLevel("N4.json")');respond(4,n4);await change;
 assert.equal(run('cfg.level'),'N4');assert.equal(run('data.items.length'),2);
 assert.equal(run('dailyLessons().flatMap(l=>l.items).length'),2);
 assert.equal(run('$("level").value'),'N4');
 const fail=run('loadLevel("N5.json")');respond(5,null,false);await fail;
 assert.equal(run('data'),null);assert.equal(run('session.length'),0);
 const removed=run('loadDefault()');respond(6,['N4.json']);await new Promise(resolve=>setImmediate(resolve));respond(7,n4);await removed;
 assert.equal(run('cfg.level'),'N4');assert.equal(run('levelFiles.length'),1);
 const empty=run('loadDefault()');respond(8,[]);await empty;
 assert.equal(run('data'),null);assert.equal(run('levelFiles.length'),0);
 run('load(fixture,"Custom.json")');assert.equal(run('cfg.level'),'Custom');
 assert.equal(run('data.items[0].level'),'Custom');
 assert(run('dailyLessons().length')>93);
 console.log('Passed: catalog discovery, file switch, request races, missing files, removed levels, empty catalog, filename labels and imported files.');
}
checkLevels().catch(e=>{console.error(e);process.exitCode=1});
