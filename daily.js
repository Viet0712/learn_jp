'use strict';
// Lessons keep dataset order and use the first item ID as a stable progress key.
let dailyPractice=null;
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
function renderDaily(selectedId){
 stopAudio();
 const lessons=dailyLessons();
 if(!lessons.length){empty(dt('noLessons'));return}
 const lesson=lessons.find(l=>l.id===selectedId)||lessons.find(l=>!dailyProgress[l.id])||lessons[0];
 const index=lessons.indexOf(lesson),completed=lessons.filter(l=>dailyProgress[l.id]).length;
 $('exercise').innerHTML=`<div class="sectionhead"><h2>${esc(dt('daily'))}</h2><span class="muted">${completed}/${lessons.length} ${esc(dt('completed'))}</span></div><p class="muted">${esc(dt('intro'))}</p><p class="muted">${esc(cfg.dailyPath==='library'?dt('scope'):at('Lộ trình sơ cấp tự biên soạn, không phải bản sao hay toàn bộ nội dung Minna no Nihongo. Mỗi bài có ngữ pháp, từ, câu và hội thoại.','An original beginner course, not a copy or complete reproduction of Minna no Nihongo.'))}</p>${completed===lessons.length?`<p class="daily-done">${esc(dt('ready'))}</p>`:''}<label for="dailyPath">${at('Lộ trình','Learning path')}</label><select id="dailyPath"><option value="course" ${cfg.dailyPath!=='library'?'selected':''}>${at('Khóa học sơ cấp có hội thoại','Beginner course with dialogues')}</option><option value="library" ${cfg.dailyPath==='library'?'selected':''}>${at('Kho kiến thức chia nhỏ','Small library lessons')}</option></select>${audioToolbar()}<label for="lessonDay">${esc(dt('day'))}</label><select id="lessonDay">${lessons.map((l,n)=>`<option value="${esc(l.id)}" ${l.id===lesson.id?'selected':''}>${esc(dt('day'))} ${n+1} · ${esc(l.level)} · ${esc(loc(l.title)||categoryName(l.category))}${dailyProgress[l.id]?' ✓':''}</option>`).join('')}</select><div class="daily-heading"><h3>${esc(dt('day'))} ${index+1} · ${esc(loc(lesson.title)||categoryName(lesson.category))}</h3><span class="muted">${lesson.items.length} ${esc(dt('items'))}${dailyProgress[lesson.id]?' · '+esc(dt('done')):''}</span></div><p>${esc(dt('goal'))}</p>${courseMaterial(lesson)}<h3>${esc(dt('learn'))}</h3><div class="daily-material">${lesson.items.map((i,n)=>`<article class="lesson-item"><div class="lesson-number">${n+1}</div><div><div class="lesson-jp" lang="ja">${jp(i.japanese)} ${audioButton(i.japanese.kana)}</div><p>${esc(loc(i.meaning))}</p>${i.note?`<p class="muted">${esc(loc(i.note))}</p>`:''}${i.verbGroup?`<p class="muted">${esc(t('groupLabel'))}: ${esc(i.verbGroup)}</p>`:''}${i.fill?`<p lang="ja">${jp(i.fill.prompt)} → ${esc(i.fill.answers.join(' / '))}</p><p class="muted">${esc(loc(i.fill.explanation))}</p>`:''}${i.conjugations?`<details><summary>${esc(t('forms'))}</summary><div class="forms">${Object.entries(i.conjugations).map(([f,j])=>`<div><span>${esc(formName(f))}</span><b lang="ja">${jp(j)} ${audioButton(j.kana)}</b></div>`).join('')}</div></details>`:''}</div></article>`).join('')}</div><button id="practiceDaily" class="wide">${esc(dt('practice'))}</button>`;
 $('dailyPath').onchange=()=>{cfg.dailyPath=$('dailyPath').value;save();renderDaily()};
 $('lessonDay').onchange=()=>renderDaily($('lessonDay').value);
 $('practiceDaily').onclick=()=>startDailyPractice(lesson);
}
function startDailyPractice(lesson){
 stopAudio();
 dailyPractice=lesson;session=[];pos=0;result=null;picked=[];count=0;right=0;revealed=false;
 for(const item of lesson.items){
  const type=item.category==='verb_groups'?'group':['hiragana','katakana'].includes(item.category)?'reading':'meaning';
  session.push(makeQ(item,type));
  if(item.conjugations){const forms=Object.keys(item.conjugations).filter(f=>f!=='dictionary');if(forms.length)session.push(makeQ(item,'conj',shuffle(forms)[0]));}
  if(item.fill)session.push(makeQ(item,'fill'));
  if(item.order)session.push(makeQ(item,'order'));
 }
 session=shuffle(session).slice(0,30);render();
}
function dailyCompletionHTML(){return `<p>${esc(dt('result'))}</p><button id="finishDaily" class="wide">${esc(dt('finish'))}</button>`}
function finishDaily(){
 const lessons=dailyLessons(),index=lessons.findIndex(l=>l.id===dailyPractice.id);
 dailyProgress[dailyPractice.id]={completedAt:now()};save();dailyPractice=null;
 renderDaily(lessons[index+1]?.id||lessons[index]?.id);stats();
}

function courseMaterial(lesson){
 if(!lesson.rules)return '';
 return `<section class="course-grammar"><h3>${at('Ngữ pháp cần học','Grammar')}</h3>${lesson.rules.map(r=>`<article class="grammar-rule"><b lang="ja">${esc(r.pattern)}</b><p>${esc(loc(r.explanation))}</p></article>`).join('')}</section><section class="course-dialogue"><h3>${at('Nghe hội thoại','Dialogue listening')}</h3><p class="muted">${at('Nghe trước, trả lời câu hỏi rồi mở lời thoại để kiểm tra.','Listen first, answer the question, then reveal the transcript.')}</p><button class="secondary" data-dialogue="${esc(lesson.id)}">▶ ${at('Nghe cả hội thoại','Play dialogue')}</button><p>${esc(loc(lesson.listening.question))}</p><details><summary>${at('Xem đáp án nghe','Listening answer')}</summary><p>${esc(loc(lesson.listening.answer))}</p></details><details><summary>${at('Lời thoại và bản dịch','Transcript and translation')}</summary>${lesson.dialogue.map(turn=>`<article class="dialogue-turn"><b>${esc(turn.speaker)}</b><div lang="ja">${jp(turn)} ${audioButton(turn.kana)}</div><p>${esc(loc(turn.meaning))}</p></article>`).join('')}</details></section>`;
}
