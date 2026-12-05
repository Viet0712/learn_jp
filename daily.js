'use strict';
// Lessons keep dataset order and use the first item ID as a stable progress key.
let dailyPractice=null,dailyPracticeScope='all';
const dailyText={vi:{daily:'Bài học hằng ngày',intro:'Học từng nhóm nhỏ, xem kiến thức trước rồi luyện tập để ghi nhớ. Bạn có thể chọn bất kỳ ngày nào và học theo tốc độ riêng.',day:'Ngày',items:'mục học',done:'Đã hoàn thành',learn:'Nội dung cần học',practice:'Luyện tập bài này',finish:'Hoàn thành bài học',back:'Về bài học',completed:'bài đã hoàn thành',goal:'Mục tiêu: đọc, hiểu nghĩa và ghi nhớ các mục dưới đây. Với động từ và tính từ, xem thêm các thể trước khi luyện.',ready:'Đã học hết lộ trình hiện tại. Bạn có thể chọn bài cũ để ôn lại.',result:'Bạn đã luyện xong bài này. Xem lại các câu sai trước khi chuyển sang ngày tiếp theo.',nextDay:'Học bài tiếp theo',noLessons:'Chưa có nội dung cho trình độ này.',scope:'Lộ trình theo trình độ đã chọn · mỗi bài tối đa 10 mục · không bắt buộc học đúng ngày lịch.'},en:{daily:'Daily lessons',intro:'Learn a small group of items, read the material first, then practice recall. Choose any day and learn at your own pace.',day:'Day',items:'items',done:'Completed',learn:'Study material',practice:'Practice this lesson',finish:'Complete lesson',back:'Back to lesson',completed:'lessons completed',goal:'Goal: read, understand and remember the items below. For verbs and adjectives, review the forms before practicing.',ready:'You have finished the current path. Select an earlier lesson to review.',result:'You have practiced this lesson. Review your mistakes before moving to the next day.',nextDay:'Next lesson',noLessons:'No content for this level.',scope:'Path for the selected level · up to 10 items per lesson · study days are flexible.'}};
function dt(k){return dailyText[cfg.lang]?.[k]??dailyText.vi[k]}
function dailyLessons(){
 if(cfg.dailyPath!=='library'&&data.courseLessons?.length)return data.courseLessons.filter(l=>cfg.level==='all'||l.level===cfg.level).map(l=>({...l,items:l.itemIds.map(id=>data.items.find(i=>i.id===id)).filter(Boolean)}));
 const lessons=[];
 const levels=unique(data.items.map(i=>i.level)).filter(l=>cfg.level==='all'||l===cfg.level);
 for(const level of levels){
  const categories=unique([...data.categories.map(c=>c.id),...data.items.map(i=>i.category)]);
  for(const category of categories){
   const items=data.items.filter(i=>i.level===level&&i.category===category);
   for(let n=0;n<items.length;n+=10){const group=items.slice(n,n+10);lessons.push({id:group[0].id,level,category,items:group});}
  }
 }
 return lessons;
}
function validateDailyProgress(p){
 if(!p||typeof p!=='object'||Array.isArray(p))throw Error('daily lessons schema');
 for(const [key,value] of Object.entries(p))if(!/^[\w-]+$/.test(key)||!value||typeof value!=='object'||!Number.isFinite(value.completedAt)||value.completedAt<0)throw Error('daily lesson '+key);
}
function renderDaily(selectedId,tab='vocabulary',page=0){
 stopAudio();document.body.classList.toggle('daily-mode',true);
 const lessons=dailyLessons();
 if(!lessons.length){empty(dt('noLessons'));return}
 const lesson=lessons.find(l=>l.id===selectedId)||lessons.find(l=>!dailyProgress[l.id])||lessons[0];
 const index=lessons.indexOf(lesson),completed=lessons.filter(l=>dailyProgress[l.id]).length;
 const tabs=[['vocabulary',at('Từ vựng','Vocabulary')],['kanji','Kanji'],['grammar',at('Ngữ pháp','Grammar')],['examples',at('Câu ví dụ','Examples')],['listening',at('Nghe hội thoại','Listening')]];
 if(!tabs.some(([id])=>id===tab))tab='vocabulary';
 $('exercise').innerHTML=`<div class="sectionhead"><h2>${esc(dt('daily'))}</h2><span class="muted">${completed}/${lessons.length} ${esc(dt('completed'))}</span></div><div class="daily-selectors"><label>${at('Lộ trình','Learning path')}<select id="dailyPath"><option value="course" ${cfg.dailyPath!=='library'?'selected':''}>${at('Khóa học sơ cấp có hội thoại','Beginner course with dialogues')}</option><option value="library" ${cfg.dailyPath==='library'?'selected':''}>${at('Kho kiến thức chia nhỏ','Small library lessons')}</option></select></label><label>${esc(dt('day'))}<select id="lessonDay">${lessons.map((l,n)=>`<option value="${esc(l.id)}" ${l.id===lesson.id?'selected':''}>${esc(dt('day'))} ${n+1} · ${esc(loc(l.title)||categoryName(l.category))}${dailyProgress[l.id]?' ✓':''}</option>`).join('')}</select></label><button id="practiceDaily">${esc(dt('practice'))}</button></div><div class="daily-heading"><h3>${esc(dt('day'))} ${index+1} · ${esc(loc(lesson.title)||categoryName(lesson.category))}</h3><span class="muted">${lesson.items.length} ${esc(dt('items'))}${lesson.kanji?.length?' · '+lesson.kanji.length+' Kanji':''}${dailyProgress[lesson.id]?' · '+esc(dt('done')):''}</span></div>${completed===lessons.length?`<p class="daily-done">${esc(dt('ready'))}</p>`:''}${audioToolbar()}${lesson.rules?`<div class="lesson-tabs" role="tablist" aria-label="${esc(dt('learn'))}">${tabs.map(([id,label])=>`<button id="tab-${id}" type="button" role="tab" aria-selected="${tab===id}" aria-controls="daily-panel" tabindex="${tab===id?0:-1}" data-daily-tab="${id}">${esc(label)}</button>`).join('')}</div><div id="daily-panel" role="tabpanel" aria-labelledby="tab-${tab}" tabindex="0">${coursePanel(lesson,tab,page)}</div>`:dailyCards(lesson.items,page,dt('learn'))}`;
 $('dailyPath').onchange=()=>{cfg.dailyPath=$('dailyPath').value;save();renderDaily()};
 $('lessonDay').onchange=()=>renderDaily($('lessonDay').value);
 $('practiceDaily').onclick=()=>startDailyPractice(lesson);
 if($('practiceDailyKanji'))$('practiceDailyKanji').onclick=()=>startDailyPractice(lesson,'kanji');
 document.querySelectorAll('[data-daily-tab]').forEach((button,n)=>{
  button.onclick=()=>{renderDaily(lesson.id,button.dataset.dailyTab);$('tab-'+button.dataset.dailyTab)?.focus()};
  button.onkeydown=e=>{let next=e.key==='ArrowRight'?(n+1)%tabs.length:e.key==='ArrowLeft'?(n+tabs.length-1)%tabs.length:e.key==='Home'?0:e.key==='End'?tabs.length-1:-1;if(next>=0){e.preventDefault();renderDaily(lesson.id,tabs[next][0]);$('tab-'+tabs[next][0])?.focus()}};
 });
 document.querySelectorAll('[data-daily-page]').forEach(button=>button.onclick=()=>{renderDaily(lesson.id,tab,Number(button.dataset.dailyPage));$('daily-panel')?.focus()});
}
function startDailyPractice(lesson,scope='all'){
 stopAudio();document.body.classList.toggle('daily-mode',false);
 dailyPractice=lesson;dailyPracticeScope=scope;session=[];pos=0;result=null;picked=[];count=0;right=0;revealed=false;
 for(const item of scope==='kanji'?[]:lesson.items){
  const type=item.category==='verb_groups'?'group':['hiragana','katakana'].includes(item.category)?'reading':'meaning';
  session.push(makeQ(item,type));
  if(item.conjugations){const forms=Object.keys(item.conjugations).filter(f=>f!=='dictionary');if(forms.length)session.push(makeQ(item,'conj',shuffle(forms)[0]));}
  if(item.fill)session.push(makeQ(item,'fill'));
  if(item.order)session.push(makeQ(item,'order'));
 }
 for(const entry of lesson.kanji||[]){const item=data.items.find(i=>i.id===entry.itemId);if(item){session.push(makeQ(item,'meaning'));session.push(makeQ(item,'reading'));}}
 session=shuffle(session);if(!lesson.rules)session=session.slice(0,30);render();
}
function dailyCompletionHTML(){return `<p>${esc(dt('result'))}</p><button id="finishDaily" class="wide">${esc(dt(dailyPracticeScope==='kanji'?'back':'finish'))}</button>`}
function finishDaily(){
 const lessons=dailyLessons(),index=lessons.findIndex(l=>l.id===dailyPractice.id);
 if(dailyPracticeScope==='kanji'){const id=dailyPractice.id;dailyPractice=null;renderDaily(id,'kanji');stats();return}
 dailyProgress[dailyPractice.id]={completedAt:now()};save();dailyPractice=null;
 renderDaily(lessons[index+1]?.id||lessons[index]?.id);stats();
}

function coursePanel(lesson,tab,page){
 if(tab==='vocabulary')return `<div class="vocabulary-list">${lessonItems(lesson.items.filter(i=>i.category==='vocabulary'),'daily-vocabulary',at('Từ vựng','Vocabulary'))}</div>`;
 if(tab==='examples')return dailyCards(lesson.items.filter(i=>i.category==='sentences'),page,at('Câu ví dụ','Example sentences'));
 if(tab==='kanji')return kanjiCards(lesson,page);
 if(tab==='grammar')return `<div class="grammar-grid">${lesson.rules.map(r=>`<article class="grammar-rule"><b lang="ja">${esc(r.pattern)}</b><p>${esc(loc(r.explanation))}</p></article>`).join('')}</div>`;
 return `<section class="course-dialogue"><div class="listening-task"><h3>${at('Nghe hội thoại','Dialogue listening')}</h3><p class="muted">${at('Nghe trước rồi mở lời thoại để kiểm tra.','Listen first, then reveal the transcript.')}</p><button class="secondary" data-dialogue="${esc(lesson.id)}">▶ ${at('Nghe cả hội thoại','Play dialogue')}</button><p>${esc(loc(lesson.listening.question))}</p><details><summary>${at('Xem đáp án nghe','Listening answer')}</summary><p>${esc(loc(lesson.listening.answer))}</p></details></div><details><summary>${at('Lời thoại và bản dịch','Transcript and translation')}</summary>${lesson.dialogue.map(turn=>`<article class="dialogue-turn"><b>${esc(turn.speaker)}</b><div lang="ja">${jp(turn)} ${audioButton(turn.kana)}</div><p>${esc(loc(turn.meaning))}</p></article>`).join('')}</details></section>`;
}
function dailyCards(items,page,title){
 const size=globalThis.matchMedia?.('(max-width: 760px)').matches?4:8;
 const pages=Math.max(1,Math.ceil(items.length/size));page=Math.max(0,Math.min(page,pages-1));
 return `<div class="card-page-head"><h3>${esc(title)} <span class="muted">(${items.length})</span></h3><div class="card-pagination"><button type="button" class="secondary" data-daily-page="${page-1}" ${page===0?'disabled':''} aria-label="${at('Trang trước','Previous page')}">←</button><span role="status">${at('Trang','Page')} ${page+1}/${pages}</span><button type="button" class="secondary" data-daily-page="${page+1}" ${page===pages-1?'disabled':''} aria-label="${at('Trang sau','Next page')}">→</button></div></div>${lessonItems(items.slice(page*size,(page+1)*size),'daily-cards','',page*size)}`;
}
function kanjiCards(lesson,page=0){
 if(!lesson.kanji?.length)return `<p class="muted">${at('Bài này chưa có Kanji riêng.','This lesson has no dedicated Kanji yet.')}</p>`;
 const size=globalThis.matchMedia?.('(max-width: 420px)').matches?1:globalThis.matchMedia?.('(max-width: 760px)').matches?2:4;
 const pages=Math.ceil(lesson.kanji.length/size);page=Math.max(0,Math.min(page,pages-1));
 return `<div class="card-page-head"><h3>Kanji (${lesson.kanji.length})</h3><button id="practiceDailyKanji" class="secondary">${at('Luyện Kanji bài này','Practice lesson Kanji')}</button></div><p class="muted">${at('Âm On/Kun thường gặp; cách đọc cụ thể phụ thuộc từ. Các từ bên dưới nằm trong bài này.','Common On/Kun readings; pronunciation depends on the word. Examples come from this lesson.')}</p>${pages>1?`<div class="card-pagination"><button class="secondary" data-daily-page="${page-1}" ${page===0?'disabled':''}>←</button><span>${at('Trang','Page')} ${page+1}/${pages}</span><button class="secondary" data-daily-page="${page+1}" ${page===pages-1?'disabled':''}>→</button></div>`:''}<div class="kanji-grid">${lesson.kanji.slice(page*size,(page+1)*size).map(k=>`<article class="kanji-card"><div class="kanji-character" lang="ja">${esc(k.character)}</div><b>${esc(loc(k.meaning))}</b><dl><div><dt>On</dt><dd lang="ja">${esc(k.on.join('・')||'—')}</dd></div><div><dt>Kun</dt><dd lang="ja">${esc(k.kun.join('・')||'—')}</dd></div></dl><div class="kanji-examples">${k.exampleIds.map(id=>data.items.find(i=>i.id===id)).filter(Boolean).map(i=>`<div lang="ja">${jp(i.japanese)} ${audioButton(i.japanese.kana)}</div><p>${esc(loc(i.meaning))}</p>`).join('')}</div></article>`).join('')}</div>`;
}

function lessonItems(items,id,title,offset=0){
 return `<section id="${id}">${title?`<h3>${esc(title)} <span class="muted">(${items.length})</span></h3>`:''}<div class="daily-material">${items.map((i,n)=>`<article class="lesson-item"><div class="lesson-number">${n+1+offset}</div><div><div class="lesson-jp" lang="ja">${jp(i.japanese)} ${audioButton(i.japanese.kana)}</div><p>${esc(loc(i.meaning))}</p>${i.note?`<p class="muted">${esc(loc(i.note))}</p>`:''}${i.verbGroup?`<p class="muted">${esc(t('groupLabel'))}: ${esc(i.verbGroup)}</p>`:''}${i.fill?`<p lang="ja">${jp(i.fill.prompt)} → ${esc(i.fill.answers.join(' / '))}</p><p class="muted">${esc(loc(i.fill.explanation))}</p>`:''}${i.conjugations?`<details><summary>${esc(t('forms'))}</summary><div class="forms">${Object.entries(i.conjugations).map(([f,j])=>`<div><span>${esc(formName(f))}</span><b lang="ja">${jp(j)} ${audioButton(j.kana)}</b></div>`).join('')}</div></details>`:''}</div></article>`).join('')}</div></section>`;
}
