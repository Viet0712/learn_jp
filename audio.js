'use strict';
let speechRun=0, speechCurrent=null;
function at(vi,en){return cfg.lang==='en'?en:vi}
function audioButton(text,label){return `<button type="button" class="secondary audio-play" data-speak="${esc(text)}" aria-label="${esc(label||at('Nghe phát âm','Listen to pronunciation'))}">▶ ${esc(label||at('Nghe','Listen'))}</button>`}
function audioToolbar(){return `<div class="audio-toolbar"><label>${at('Tốc độ nghe','Playback speed')} <select id="audioRate"><option value="0.7" ${cfg.audioRate===0.7?'selected':''}>0.7×</option><option value="0.85" ${!cfg.audioRate||cfg.audioRate===0.85?'selected':''}>0.85×</option><option value="1" ${cfg.audioRate===1?'selected':''}>1×</option></select></label><button class="secondary" type="button" data-audio-stop>${at('Dừng nghe','Stop')}</button><span id="audioStatus" role="status" class="muted">${at('Giọng tổng hợp tiếng Nhật của thiết bị; không phải bản thu của giáo trình.','Japanese device speech; not a textbook recording.')}</span></div>`}
function stopAudio(){speechRun++;speechCurrent=null;if(globalThis.speechSynthesis)globalThis.speechSynthesis.cancel()}
function audioStatus(message){if($('audioStatus'))$('audioStatus').textContent=message;else notice(message)}
function speakJapanese(lines){
 stopAudio();
 if(!globalThis.speechSynthesis||!globalThis.SpeechSynthesisUtterance){audioStatus(at('Trình duyệt chưa hỗ trợ đọc thành tiếng.','Speech is unavailable in this browser.'));return}
 const synth=globalThis.speechSynthesis,run=speechRun;
 function begin(){
  if(run!==speechRun)return;
  const voice=synth.getVoices().find(v=>/^ja(?:-|_)/i.test(v.lang)||v.lang==='ja');
  if(!voice){audioStatus(at('Chưa có giọng tiếng Nhật. Hãy cài giọng Nhật trong cài đặt giọng nói của thiết bị rồi thử lại.','No Japanese voice found. Install a Japanese speech voice on your device and retry.'));return}
  const queue=Array.isArray(lines)?lines:[lines];let index=0;
  function next(){
   if(run!==speechRun)return;
   if(index>=queue.length){speechCurrent=null;audioStatus(at('Đã nghe xong.','Playback finished.'));return}
   const u=new SpeechSynthesisUtterance(queue[index++]);speechCurrent=u;u.lang='ja-JP';u.voice=voice;u.rate=Number(cfg.audioRate)||0.85;
   u.onend=next;u.onerror=e=>{if(run===speechRun&&e.error!=='canceled'&&e.error!=='interrupted')audioStatus(at('Không phát được âm thanh. Thử lại hoặc kiểm tra giọng Nhật trên thiết bị.','Playback failed. Retry or check your Japanese voice.'))};
   audioStatus(at('Đang nghe…','Playing…'));synth.speak(u);
  }
  next();
 }
 if(synth.getVoices().length)begin();else{audioStatus(at('Đang tải giọng đọc…','Loading voices…'));setTimeout(begin,600)}
}
document.addEventListener('click',e=>{
 const play=e.target.closest('[data-speak]');if(play)speakJapanese(play.dataset.speak);
 if(e.target.closest('[data-audio-stop]')){stopAudio();audioStatus(at('Đã dừng.','Stopped.'))}
 const all=e.target.closest('[data-dialogue]');if(all){const lesson=dailyLessons().find(l=>l.id===all.dataset.dialogue);if(lesson?.dialogue)speakJapanese(lesson.dialogue.map(x=>x.kana))}
});
document.addEventListener('change',e=>{if(e.target.id==='audioRate'){cfg.audioRate=Number(e.target.value);save()}});
globalThis.addEventListener?.('pagehide',stopAudio);
