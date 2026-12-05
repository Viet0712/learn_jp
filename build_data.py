import json
from pathlib import Path
items=[]
cats=[('hiragana','Hiragana','Hiragana'),('katakana','Katakana','Katakana'),('kanji','Kanji','Kanji'),('vocabulary','Từ vựng','Vocabulary'),('particles','Trợ từ','Particles'),('collocations','Cụm từ + trợ từ','Collocations'),('verb_groups','Nhóm động từ','Verb groups'),('verb_conjugation','Chia động từ','Verb conjugation'),('adjectives','Chia tính từ','Adjective conjugation'),('grammar','Ngữ pháp','Grammar'),('expressions','Giao tiếp','Expressions'),('adverbs','Trạng từ & từ nối','Adverbs & connectors'),('sentences','Cấu trúc câu','Sentence structure')]
def add(cat,text,kana,vi,en,**extra):
 d=dict(id=f'n5-{cat}-{1+sum(i["category"]==cat for i in items):03}',level='N5',category=cat,japanese={'text':text,'kana':kana},meaning={'vi':vi,'en':en},**extra);items.append(d);return d
def rows(cat,s):
 for line in s.strip().splitlines():
  if line.strip(): add(cat,*line.split('|'))
# kana incl digraphs
base='あいうえお かきくけこ さしすせそ たちつてと なにぬねの はひふへほ まみむめも やゆよ らりるれろ わをん がぎぐげご ざじずぜぞ だぢづでど ばびぶべぼ ぱぴぷぺぽ'.split()
rom='a i u e o ka ki ku ke ko sa shi su se so ta chi tsu te to na ni nu ne no ha hi fu he ho ma mi mu me mo ya yu yo ra ri ru re ro wa o n ga gi gu ge go za ji zu ze zo da ji zu de do ba bi bu be bo pa pi pu pe po'.split()
chars=''.join(base)
assert len(chars)==len(rom)
for cat,offset in [('hiragana',0),('katakana',96)]:
 for c,r in zip(chars,rom):
  c=chr(ord(c)+offset); add(cat,c,c,r,r,tags=['kana'],answers=[r,'wo'] if c in 'をヲ' else [r])
 for c,r in [('き','ky'),('し','sh'),('ち','ch'),('に','ny'),('ひ','hy'),('み','my'),('り','ry'),('ぎ','gy'),('じ','j'),('び','by'),('ぴ','py')]:
  for y,v in [('ゃ','a'),('ゅ','u'),('ょ','o')]:
   t=''.join(chr(ord(x)+offset) for x in c+y);add(cat,t,t,r+v,r+v,tags=['digraph'])
rows('kanji','''日|ひ・にち|Ngày, mặt trời|Day, sun
月|つき・げつ|Tháng, mặt trăng|Month, moon
火|ひ・か|Lửa|Fire
水|みず・すい|Nước|Water
木|き・もく|Cây, gỗ|Tree, wood
金|かね・きん|Tiền, vàng|Money, gold
土|つち・ど|Đất|Earth
人|ひと・じん・にん|Người|Person
一|いち・ひと|Một|One
二|に・ふた|Hai|Two
三|さん・み|Ba|Three
四|し・よん|Bốn|Four
五|ご・いつ|Năm|Five
六|ろく・む|Sáu|Six
七|しち・なな|Bảy|Seven
八|はち・や|Tám|Eight
九|きゅう・く|Chín|Nine
十|じゅう・とお|Mười|Ten
百|ひゃく|Trăm|Hundred
千|せん|Nghìn|Thousand
万|まん|Vạn|Ten thousand
円|えん|Yên, tròn|Yen, circle
年|とし・ねん|Năm|Year
時|とき・じ|Giờ, thời gian|Time, hour
分|ふん・ぶん|Phút, phần|Minute, part
半|はん|Nửa|Half
今|いま・こん|Bây giờ|Now
前|まえ・ぜん|Trước|Before, front
後|あと・うしろ・ご|Sau|After, behind
午|ご|Buổi trưa (午前・午後)|Noon
毎|まい|Mỗi|Every
週|しゅう|Tuần|Week
上|うえ・じょう|Trên|Above
下|した・か|Dưới|Below
中|なか・ちゅう|Trong, giữa|Inside, middle
外|そと・がい|Ngoài|Outside
右|みぎ|Phải|Right
左|ひだり|Trái|Left
東|ひがし・とう|Đông|East
西|にし・せい|Tây|West
南|みなみ・なん|Nam|South
北|きた・ほく|Bắc|North
大|おお・だい|Lớn|Big
小|ちい・しょう|Nhỏ|Small
高|たか・こう|Cao, đắt|High, expensive
安|やす・あん|Rẻ, an toàn|Cheap, safe
新|あたら・しん|Mới|New
古|ふる・こ|Cũ|Old
長|なが・ちょう|Dài|Long
白|しろ・はく|Trắng|White
黒|くろ・こく|Đen|Black
赤|あか・せき|Đỏ|Red
青|あお・せい|Xanh lam|Blue
山|やま・さん|Núi|Mountain
川|かわ|Sông|River
田|た・でん|Ruộng|Rice field
雨|あめ・う|Mưa|Rain
空|そら・くう|Bầu trời, trống|Sky, empty
天|てん|Trời|Heaven
気|き|Khí, tinh thần|Spirit, air
電|でん|Điện|Electricity
車|くるま・しゃ|Xe|Vehicle
駅|えき|Ga|Station
道|みち・どう|Đường|Road
国|くに・こく|Nước, quốc gia|Country
本|ほん・もと|Sách, gốc|Book, origin
学|がく・まな|Học|Study
校|こう|Trường|School
先|さき・せん|Trước|Ahead
生|せい・い・う|Sống, sinh|Life, birth
名|な・めい|Tên|Name
語|ご|Ngôn ngữ|Language
文|ぶん・もん|Văn, câu|Sentence, writing
字|じ|Chữ|Character
読|よ・どく|Đọc|Read
書|か・しょ|Viết|Write
聞|き・ぶん|Nghe, hỏi|Hear, ask
話|はな・わ|Nói|Speak
見|み・けん|Xem|See
食|た・しょく|Ăn|Eat
飲|の・いん|Uống|Drink
行|い・こう|Đi|Go
来|く・らい|Đến|Come
帰|かえ・き|Về|Return
入|はい・にゅう|Vào|Enter
出|で・しゅつ|Ra|Exit
休|やす・きゅう|Nghỉ|Rest
会|あ・かい|Gặp, hội|Meet
社|しゃ|Công ty|Company
店|みせ・てん|Cửa hàng|Shop
買|か・ばい|Mua|Buy
何|なに・なん|Gì|What
男|おとこ・だん|Nam|Man
女|おんな・じょ|Nữ|Woman
子|こ・し|Trẻ, con|Child
父|ちち・ふ|Cha|Father
母|はは・ぼ|Mẹ|Mother
友|とも・ゆう|Bạn|Friend
口|くち・こう|Miệng|Mouth
目|め・もく|Mắt|Eye
耳|みみ・じ|Tai|Ear
手|て・しゅ|Tay|Hand
足|あし・そく|Chân|Foot
力|ちから・りょく|Sức mạnh|Power''')
rows('vocabulary','''学校|がっこう|Trường học|School
会社|かいしゃ|Công ty|Company
駅|えき|Ga|Station
電車|でんしゃ|Tàu điện|Train
バス|バス|Xe buýt|Bus
スーパー|スーパー|Siêu thị|Supermarket
コンビニ|コンビニ|Cửa hàng tiện lợi|Convenience store
家|いえ|Nhà|House
部屋|へや|Phòng|Room
机|つくえ|Bàn|Desk
椅子|いす|Ghế|Chair
公園|こうえん|Công viên|Park
友達|ともだち|Bạn bè|Friend
先生|せんせい|Giáo viên|Teacher
学生|がくせい|Học sinh, sinh viên|Student
家族|かぞく|Gia đình|Family
日本語|にほんご|Tiếng Nhật|Japanese
英語|えいご|Tiếng Anh|English
ご飯|ごはん|Cơm, bữa ăn|Rice, meal
パン|パン|Bánh mì|Bread
コーヒー|コーヒー|Cà phê|Coffee
お茶|おちゃ|Trà|Tea
水|みず|Nước|Water
音楽|おんがく|Âm nhạc|Music
ニュース|ニュース|Tin tức|News
テレビ|テレビ|Tivi|Television
写真|しゃしん|Ảnh|Photo
手紙|てがみ|Thư|Letter
仕事|しごと|Công việc|Work
買い物|かいもの|Mua sắm|Shopping
料理|りょうり|Nấu ăn, món ăn|Cooking, dish
食べ物|たべもの|Đồ ăn|Food
飲み物|のみもの|Đồ uống|Drink
お金|おかね|Tiền|Money
時間|じかん|Thời gian|Time
今日|きょう|Hôm nay|Today
昨日|きのう|Hôm qua|Yesterday
明日|あした|Ngày mai|Tomorrow
朝|あさ|Buổi sáng|Morning
昼|ひる|Buổi trưa|Noon
夜|よる|Buổi tối|Night
今週|こんしゅう|Tuần này|This week
来週|らいしゅう|Tuần sau|Next week
先週|せんしゅう|Tuần trước|Last week
何|なに・なん|Cái gì|What
誰|だれ|Ai|Who
どこ|どこ|Ở đâu|Where
いつ|いつ|Khi nào|When
いくら|いくら|Bao nhiêu tiền|How much
いくつ|いくつ|Bao nhiêu cái, tuổi|How many, how old
これ|これ|Cái này|This
それ|それ|Cái đó|That
あれ|あれ|Cái kia|That over there
この|この|… này|This (noun)
その|その|… đó|That (noun)
あの|あの|… kia|That (noun) over there
トイレ|トイレ|Nhà vệ sinh|Restroom
病院|びょういん|Bệnh viện|Hospital
薬|くすり|Thuốc|Medicine
傘|かさ|Ô|Umbrella
靴|くつ|Giày|Shoes
服|ふく|Quần áo|Clothes
箸|はし|Đũa|Chopsticks
ペン|ペン|Bút|Pen
犬|いぬ|Chó|Dog
猫|ねこ|Mèo|Cat''')
rows('particles','''は|は|Chủ đề (đọc wa)|Topic marker (pronounced wa)
が|が|Chủ ngữ; đối tượng của 好き・分かる|Subject; target of likes or understanding
を|を|Đối tượng hành động; đường đi, nơi rời khỏi (đọc o)|Object; route or departure (pronounced o)
に|に|Đích đến, thời điểm, nơi tồn tại, người nhận|Destination, time, existence, recipient
で|で|Nơi hành động; phương tiện, công cụ|Action location; means, instrument
へ|へ|Hướng đến (đọc e)|Direction (pronounced e)
の|の|Sở hữu, bổ nghĩa danh từ|Possession, noun modification
と|と|Và (liệt kê đầy đủ); cùng với|And (complete list); with
も|も|Cũng|Also
か|か|Câu hỏi; hoặc|Question; or
から|から|Từ; vì|From; because
まで|まで|Đến, cho đến|Until; as far as
より|より|So với|Than
や|や|Liệt kê không đầy đủ|Non-exhaustive listing
だけ|だけ|Chỉ|Only
ね|ね|Nhỉ, nhé; tìm sự đồng tình|Right?; seeking agreement
よ|よ|Thông báo, nhấn mạnh|Informing, emphasis
など|など|Vân vân|And so on
ぐらい|ぐらい|Khoảng (lượng hoặc thời gian kéo dài)|Approximately (amount or duration)
ごろ|ごろ|Khoảng một thời điểm|Around a point in time''')
rows('collocations','''ご飯を食べる|ごはんをたべる|Ăn cơm|Eat rice
水を飲む|みずをのむ|Uống nước|Drink water
本を読む|ほんをよむ|Đọc sách|Read a book
手紙を書く|てがみをかく|Viết thư|Write a letter
音楽を聞く|おんがくをきく|Nghe nhạc|Listen to music
ニュースを聞く|ニュースをきく|Nghe tin tức|Listen to the news
テレビを見る|テレビをみる|Xem tivi|Watch TV
写真を撮る|しゃしんをとる|Chụp ảnh|Take a photo
日本語を勉強する|にほんごをべんきょうする|Học tiếng Nhật|Study Japanese
日本語を話す|にほんごをはなす|Nói tiếng Nhật|Speak Japanese
車を運転する|くるまをうんてんする|Lái xe|Drive a car
服を買う|ふくをかう|Mua quần áo|Buy clothes
ドアを開ける|ドアをあける|Mở cửa|Open the door
ドアを閉める|ドアをしめる|Đóng cửa|Close the door
電気をつける|でんきをつける|Bật đèn|Turn on the light
電気を消す|でんきをけす|Tắt đèn|Turn off the light
手を洗う|てをあらう|Rửa tay|Wash hands
歯を磨く|はをみがく|Đánh răng|Brush teeth
シャワーを浴びる|シャワーをあびる|Tắm vòi sen|Take a shower
仕事をする|しごとをする|Làm việc|Work
学校に行く|がっこうにいく|Đi đến trường|Go to school
家に帰る|いえにかえる|Về nhà|Go home
日本に来る|にほんにくる|Đến Nhật|Come to Japan
電車に乗る|でんしゃにのる|Lên tàu|Board a train
バスに乗る|バスにのる|Lên xe buýt|Board a bus
椅子に座る|いすにすわる|Ngồi lên ghế|Sit on a chair
部屋に入る|へやにはいる|Vào phòng|Enter a room
お風呂に入る|おふろにはいる|Tắm bồn|Take a bath
友達に会う|ともだちにあう|Gặp bạn|Meet a friend
先生に聞く|せんせいにきく|Hỏi giáo viên|Ask the teacher
母に電話する|ははにでんわする|Gọi điện cho mẹ|Call mother
友達に手紙を書く|ともだちにてがみをかく|Viết thư cho bạn|Write to a friend
先生に習う|せんせいにならう|Học từ giáo viên|Learn from a teacher
友達にあげる|ともだちにあげる|Tặng bạn|Give to a friend
７時に起きる|しちじにおきる|Dậy lúc 7 giờ|Get up at seven
会社にいる|かいしゃにいる|Có mặt ở công ty|Be at the office
机の上にある|つくえのうえにある|Có ở trên bàn|Be on the desk
家で食べる|いえでたべる|Ăn ở nhà|Eat at home
学校で勉強する|がっこうでべんきょうする|Học ở trường|Study at school
会社で働く|かいしゃではたらく|Làm ở công ty|Work at a company
公園で遊ぶ|こうえんであそぶ|Chơi ở công viên|Play in the park
スーパーで買う|スーパーでかう|Mua ở siêu thị|Buy at a supermarket
電車で行く|でんしゃでいく|Đi bằng tàu|Go by train
車で帰る|くるまでかえる|Về bằng ô tô|Return by car
箸で食べる|はしでたべる|Ăn bằng đũa|Eat with chopsticks
ペンで書く|ペンでかく|Write with a pen|Write with a pen
日本語で話す|にほんごではなす|Nói bằng tiếng Nhật|Speak in Japanese
一人で行く|ひとりでいく|Đi một mình|Go alone
みんなで食べる|みんなでたべる|Cùng nhau ăn|Eat together
日本語が分かる|にほんごがわかる|Hiểu tiếng Nhật|Understand Japanese
日本語ができる|にほんごができる|Biết sử dụng tiếng Nhật|Can use Japanese
猫が好き|ねこがすき|Thích mèo|Like cats
野菜が嫌い|やさいがきらい|Ghét rau|Dislike vegetables
料理が上手|りょうりがじょうず|Nấu ăn giỏi|Good at cooking
歌が下手|うたがへた|Hát dở|Bad at singing
車が欲しい|くるまがほしい|Muốn có xe|Want a car
お金がある|おかねがある|Có tiền|Have money
時間がない|じかんがない|Không có thời gian|Have no time
子供がいる|こどもがいる|Có trẻ em/con|There is a child; have children
雨が降る|あめがふる|Trời mưa|It rains
雪が降る|ゆきがふる|Tuyết rơi|It snows
お腹が空く|おなかがすく|Đói bụng|Get hungry
喉が渇く|のどがかわく|Khát nước|Get thirsty
頭が痛い|あたまがいたい|Đau đầu|Have a headache
友達と話す|ともだちとはなす|Nói chuyện với bạn|Talk with a friend
家族と住む|かぞくとすむ|Sống cùng gia đình|Live with family
友達と遊ぶ|ともだちとあそぶ|Chơi cùng bạn|Play with a friend
友達と行く|ともだちといく|Đi cùng bạn|Go with a friend
母と買い物する|ははとかいものする|Mua sắm cùng mẹ|Shop with mother
父と母|ちちとはは|Bố và mẹ|Father and mother
家を出る|いえをでる|Ra khỏi nhà|Leave home
電車を降りる|でんしゃをおりる|Xuống tàu|Get off the train
バスを降りる|バスをおりる|Xuống xe buýt|Get off the bus
道を歩く|みちをあるく|Đi bộ trên đường|Walk along a road
公園を散歩する|こうえんをさんぽする|Đi dạo qua công viên|Walk through a park
道を渡る|みちをわたる|Băng qua đường|Cross a road
角を曲がる|かどをまがる|Rẽ ở góc đường|Turn at the corner''')
# Fix typo
for i in items:
 if i['japanese']['text']=='ペンで書く':i['meaning']['vi']='Viết bằng bút'
# conjugation pairs based on explicit group and reading; orthography and kana
forms=[('dictionary','Từ điển','Dictionary'),('masu','Thể ます','Polite nonpast'),('masen','Thể ません','Polite negative'),('mashita','Thể ました','Polite past'),('masendeshita','Thể ませんでした','Polite past negative'),('te','Thể て','Te-form'),('nai','Thể ない','Plain negative'),('ta','Thể た','Plain past'),('nakatta','Thể なかった','Plain past negative'),('tai','Thể たい','Want to do')]
map_i=dict(zip('うくぐすつぬぶむる','いきぎしちにびみり'));map_a=dict(zip('うくぐすつぬぶむる','わかがさたなばまら'))
def conj(s,g):
 if g==1:
  stem=s[:-1];end=s[-1];m=stem+map_i[end];n=stem+map_a[end]+'ない';t=stem+('って' if end in 'うつる' else 'んで' if end in 'むぶぬ' else {'く':'いて','ぐ':'いで','す':'して'}[end]);
  if s in ('行く','いく'):t=stem+'って'
  if s=='ある':n='ない'
 elif g==2:m=s[:-1];n=m+'ない';t=m+'て'
 elif s.endswith('する'):m=s[:-2]+'し';n=m+'ない';t=m+'て'
 else:m='来' if s=='来る' else 'き';n='来ない' if s=='来る' else 'こない';t=m+'て'
 return dict(dictionary=s,masu=m+'ます',masen=m+'ません',mashita=m+'ました',masendeshita=m+'ませんでした',te=t,nai=n,ta=t[:-1]+('た' if t.endswith('て') else 'だ'),nakatta=n[:-1]+'かった',tai=m+'たい')
verbs='''買う|かう|Mua|Buy|1
書く|かく|Viết|Write|1
聞く|きく|Nghe, hỏi|Listen, ask|1
泳ぐ|およぐ|Bơi|Swim|1
話す|はなす|Nói|Speak|1
待つ|まつ|Đợi|Wait|1
死ぬ|しぬ|Chết|Die|1
遊ぶ|あそぶ|Chơi|Play|1
飲む|のむ|Uống|Drink|1
帰る|かえる|Về|Return|1
入る|はいる|Vào|Enter|1
走る|はしる|Chạy|Run|1
知る|しる|Biết|Know|1
切る|きる|Cắt|Cut|1
要る|いる|Cần|Need|1
減る|へる|Giảm|Decrease|1
滑る|すべる|Trượt|Slip|1
喋る|しゃべる|Trò chuyện|Chat|1
行く|いく|Đi|Go|1
乗る|のる|Lên xe|Board|1
座る|すわる|Ngồi|Sit|1
会う|あう|Gặp|Meet|1
読む|よむ|Đọc|Read|1
撮る|とる|Chụp|Take a photo|1
働く|はたらく|Làm việc|Work|1
洗う|あらう|Rửa|Wash|1
磨く|みがく|Đánh, chải|Brush|1
消す|けす|Tắt, xóa|Turn off, erase|1
歩く|あるく|Đi bộ|Walk|1
渡る|わたる|Băng qua|Cross|1
曲がる|まがる|Rẽ|Turn|1
住む|すむ|Sống|Live|1
習う|ならう|Học từ ai|Learn|1
分かる|わかる|Hiểu|Understand|1
ある|ある|Có (vật)|Exist (inanimate)|1
降る|ふる|Rơi (mưa, tuyết)|Fall (rain, snow)|1
食べる|たべる|Ăn|Eat|2
見る|みる|Xem|See|2
起きる|おきる|Dậy|Get up|2
寝る|ねる|Ngủ|Sleep|2
教える|おしえる|Dạy|Teach|2
開ける|あける|Mở|Open|2
閉める|しめる|Đóng|Close|2
忘れる|わすれる|Quên|Forget|2
借りる|かりる|Mượn|Borrow|2
降りる|おりる|Xuống xe|Get off|2
着る|きる|Mặc|Wear|2
変える|かえる|Thay đổi|Change|2
いる|いる|Có (người, động vật)|Exist (animate)|2
浴びる|あびる|Tắm|Shower|2
出る|でる|Ra|Exit|2
つける|つける|Bật|Turn on|2
あげる|あげる|Tặng|Give|2
できる|できる|Có thể|Can|2
する|する|Làm|Do|3
来る|くる|Đến|Come|3
勉強する|べんきょうする|Học|Study|3
仕事する|しごとする|Làm việc|Work|3
運動する|うんどうする|Vận động|Exercise|3
電話する|でんわする|Gọi điện|Call|3
掃除する|そうじする|Dọn dẹp|Clean|3
料理する|りょうりする|Nấu ăn|Cook|3
散歩する|さんぽする|Đi dạo|Walk|3
運転する|うんてんする|Lái xe|Drive|3'''
for line in verbs.splitlines():
 t,k,vi,en,g=line.split('|');g=int(g);a,b=conj(t,g),conj(k,g)
 # avoid unnatural volitional desire of existential verbs
 if t in ('ある','いる','できる','分かる','要る'):a.pop('tai');b.pop('tai')
 exception=t in '帰る 入る 走る 知る 切る 要る 減る 滑る 喋る 行く ある'.split()
 note={'vi':f'Nhóm {g}'+(' — ngoại lệ cần nhớ.' if exception else '.'),'en':f'Group {g}'+(' — memorize this exception.' if exception else '.')}
 add('verb_conjugation',t,k,vi,en,verbGroup=g,tags=[f'group{g}']+(['exception'] if exception else []),note=note,conjugations={f:{'text':a[f],'kana':b[f]} for f in a})
# use group questions derived from verbs, no duplicate records needed, category alias generated by engine
for t,k,vi,en,g in [x.split('|') for x in verbs.splitlines()]:
 add('verb_groups',t,k,vi,en,verbGroup=int(g),note={'vi':f'Nhóm {g}.','en':f'Group {g}.'})
for line in '''高い|たかい|Cao, đắt|High, expensive|i
安い|やすい|Rẻ|Cheap|i
新しい|あたらしい|Mới|New|i
古い|ふるい|Cũ|Old|i
大きい|おおきい|Lớn|Big|i
小さい|ちいさい|Nhỏ|Small|i
おいしい|おいしい|Ngon|Delicious|i
楽しい|たのしい|Vui|Fun|i
忙しい|いそがしい|Bận|Busy|i
寒い|さむい|Lạnh|Cold|i
暑い|あつい|Nóng (thời tiết)|Hot (weather)|i
難しい|むずかしい|Khó|Difficult|i
易しい|やさしい|Dễ|Easy|i
いい|いい|Tốt|Good|i
静か|しずか|Yên tĩnh|Quiet|na
きれい|きれい|Đẹp, sạch|Beautiful, clean|na
元気|げんき|Khỏe|Healthy|na
便利|べんり|Tiện lợi|Convenient|na
有名|ゆうめい|Nổi tiếng|Famous|na
好き|すき|Thích|Like|na
嫌い|きらい|Ghét|Dislike|na
上手|じょうず|Giỏi|Skillful|na
下手|へた|Kém|Unskillful|na'''.splitlines():
 t,k,vi,en,g=line.split('|')
 def ac(x):
  if g=='i':
   p='よ' if x=='いい' else x[:-1];return dict(dictionary=x,negative=p+'くない',past=p+'かった',past_negative=p+'くなかった',te=p+'くて',adverb=p+'く')
  return dict(dictionary=x,negative=x+'ではない',past=x+'だった',past_negative=x+'ではなかった',te=x+'で',adverb=x+'に')
 a,b=ac(t),ac(k);add('adjectives',t,k,vi,en,adjectiveGroup=g,note={'vi':'Tính từ '+g,'en':g+'-adjective'},conjugations={f:{'text':a[f],'kana':b[f]} for f in a})
rows('grammar','''～が好きです|～がすきです|Thích…|Like…
～が欲しいです|～がほしいです|Muốn có…|Want something
～たいです|～たいです|Muốn làm… (gốc ます)|Want to do (masu stem)
～たくないです|～たくないです|Không muốn làm…|Do not want to do
～に行きます|～にいきます|Đi để làm… (gốc ます)|Go to do (masu stem)
～ませんか|～ませんか|Cùng làm… không?|Would you like to…?
～ましょう|～ましょう|Cùng làm… nào|Let's…
～てください|～てください|Hãy làm…|Please do…
～ないでください|～ないでください|Xin đừng làm…|Please do not…
～てもいいです|～てもいいです|Được phép làm…|May do…
～てはいけません|～てはいけません|Không được làm…|Must not do…
～ています|～ています|Đang làm; trạng thái; thói quen|Ongoing action; state; habit
～てから|～てから|Sau khi làm…|After doing…
～なくてもいいです|～なくてもいいです|Không cần làm…|Need not do…
～なければなりません|～なければなりません|Phải làm…|Must do…
～ことができます|～ことができます|Có thể làm… (thể từ điển)|Can do (dictionary form)
～前に|～まえに|Trước khi…|Before…
～後で|～あとで|Sau khi…|After…
～とき|～とき|Khi…|When…
～から|～から|Vì…|Because…
～より|～より|So với…|Than…
～のほうが|～のほうが|Phía… thì hơn|… is more…
～の中で|～のなかで|Trong số…|Among…
～になる|～になる|Trở thành…|Become…
～がある／いる|～がある／いる|Có…|There is/are…
～たことがあります|～たことがあります|Đã từng làm…|Have done before
～たり～たりします|～たり～たりします|Làm những việc như…|Do things such as…
～たほうがいいです|～たほうがいいです|Nên làm…|Should do…
～ないほうがいいです|～ないほうがいいです|Tốt hơn không làm…|Better not do…
～と思います|～とおもいます|Tôi nghĩ rằng…|I think that…
～です|～です|Là… (lịch sự)|To be (polite)
～じゃありません|～じゃありません|Không phải là…|Is not…
～でした|～でした|Đã là…|Was…
～じゃありませんでした|～じゃありませんでした|Đã không phải là…|Was not…''')
# mark commonly taught at N5/N4 boundary without claiming official coverage
for i in items:
 if i['category']=='grammar' and i['japanese']['text'] in ['～と思います','～たことがあります','～たり～たりします','～たほうがいいです','～ないほうがいいです']:
  i['tags']=['bridge'];i['note']={'vi':'Mở rộng N5–N4; không phải trọng tâm bắt buộc.','en':'N5–N4 bridge; not a core requirement.'}
rows('expressions','''はじめまして|はじめまして|Rất vui được gặp lần đầu|Nice to meet you
よろしくお願いします|よろしくおねがいします|Mong được giúp đỡ|Pleased to meet you; thank you in advance
おはようございます|おはようございます|Chào buổi sáng|Good morning
こんにちは|こんにちは|Xin chào|Hello
こんばんは|こんばんは|Chào buổi tối|Good evening
ありがとうございます|ありがとうございます|Cảm ơn|Thank you
すみません|すみません|Xin lỗi; xin phép hỏi|Excuse me; sorry
そうですか|そうですか|Vậy à|I see
そうですね|そうですね|Đúng vậy nhỉ|That's right, isn't it?
そうです|そうです|Đúng vậy|That's right
ちがいます|ちがいます|Không phải|That's not right
なるほど|なるほど|Ra là vậy|I see now
もちろん|もちろん|Tất nhiên|Of course
大丈夫です|だいじょうぶです|Không sao, ổn|It's okay
分かりました|わかりました|Tôi hiểu rồi|I understand
分かりません|わかりません|Tôi không hiểu|I don't understand
もう一度|もういちど|Một lần nữa|One more time
ちょっと待ってください|ちょっとまってください|Xin đợi một chút|Please wait a moment
ゆっくり話してください|ゆっくりはなしてください|Xin nói chậm|Please speak slowly
どういう意味ですか|どういういみですか|Có nghĩa là gì?|What does it mean?
何と言いますか|なんといいますか|Gọi là gì?|What is it called?
どうしましたか|どうしましたか|Có chuyện gì vậy?|What's wrong?
どうしたんですか|どうしたんですか|Bạn bị sao vậy?|What's the matter?
お願いします|おねがいします|Xin nhờ, làm ơn|Please
失礼します|しつれいします|Xin phép|Excuse me
お疲れ様です|おつかれさまです|Cảm ơn đã vất vả|Thanks for your hard work
お先に失礼します|おさきにしつれいします|Xin phép về trước|Excuse me for leaving first
いただきます|いただきます|Xin phép dùng bữa|Said before eating
ごちそうさまでした|ごちそうさまでした|Cảm ơn vì bữa ăn|Thank you for the meal
行ってきます|いってきます|Tôi đi rồi sẽ về|I'm leaving; I'll be back
行ってらっしゃい|いってらっしゃい|Đi rồi về nhé|Take care; see you later
ただいま|ただいま|Tôi về rồi|I'm home
お帰りなさい|おかえりなさい|Mừng bạn về|Welcome home''')
rows('adverbs','''毎日|まいにち|Mỗi ngày|Every day
毎朝|まいあさ|Mỗi sáng|Every morning
毎晩|まいばん|Mỗi tối|Every evening
毎週|まいしゅう|Mỗi tuần|Every week
いつも|いつも|Luôn luôn|Always
よく|よく|Thường xuyên|Often
ときどき|ときどき|Thỉnh thoảng|Sometimes
たまに|たまに|Đôi khi|Occasionally
あまり～ない|あまり～ない|Không… lắm|Not very…
全然～ない|ぜんぜん～ない|Hoàn toàn không|Not at all
もう|もう|Đã, rồi|Already
まだ|まだ|Vẫn, chưa|Still, not yet
これから|これから|Từ bây giờ|From now on
今から|いまから|Từ lúc này|Starting now
７時ごろ|しちじごろ|Khoảng 7 giờ|Around seven
２時間ぐらい|にじかんぐらい|Khoảng 2 tiếng|About two hours
１週間に３回|いっしゅうかんにさんかい|3 lần mỗi tuần|Three times a week
朝から晩まで|あさからばんまで|Từ sáng đến tối|From morning to night
とても|とても|Rất|Very
すごく|すごく|Rất, cực kỳ|Really, extremely
ちょっと|ちょっと|Một chút|A little
少し|すこし|Một ít|A little
たくさん|たくさん|Nhiều|A lot
もっと|もっと|Hơn nữa|More
一番|いちばん|Nhất|Most
だいたい|だいたい|Đại khái, khoảng|Roughly
そして|そして|Và, sau đó|And then
それから|それから|Sau đó|After that
でも|でも|Nhưng|But
しかし|しかし|Tuy nhiên|However
だから|だから|Vì vậy|Therefore
それでは|それでは|Vậy thì|Well then
じゃあ|じゃあ|Vậy thì (giao tiếp)|Well then (casual)
どうして|どうして|Tại sao|Why
どうやって|どうやって|Bằng cách nào|How
どのくらい|どのくらい|Bao lâu, bao nhiêu|How long, how much
どんな|どんな|Loại nào|What kind of
どう|どう|Thế nào|How''')
# structured fill and ordering questions. Multiple plausible alternatives accepted in typing and never used as distractors.
for line in '''電車に乗ります。|でんしゃにのります。|Lên tàu.|Board a train.|電車（　）乗ります。|でんしゃ（　）のります。|に|を,で,が|乗る đi với に.|乗る takes に.|電車/に/乗ります。
電車で会社に行きます。|でんしゃでかいしゃにいきます。|Đi đến công ty bằng tàu.|Go to work by train.|電車（　）会社に行きます。|でんしゃ（　）かいしゃにいきます。|で|に,を,が|で chỉ phương tiện.|で marks means of transport.|電車で/会社に/行きます。
ニュースを聞きます。|ニュースをききます。|Nghe tin tức.|Listen to the news.|ニュース（　）聞きます。|ニュース（　）ききます。|を|に,で,が|を chỉ nội dung nghe.|を marks the thing listened to.|ニュース/を/聞きます。
先生に聞きます。|せんせいにききます。|Hỏi giáo viên.|Ask the teacher.|先生（　）聞きます。|せんせい（　）ききます。|に|を,で,が|に chỉ người được hỏi.|に marks the person asked.|先生/に/聞きます。
部屋に猫がいます。|へやにねこがいます。|Có mèo trong phòng.|There is a cat in the room.|部屋（　）猫がいます。|へや（　）ねこがいます。|に|で,を,へ|に chỉ nơi tồn tại.|に marks the location of existence.|部屋に/猫が/います。
公園で遊びます。|こうえんであそびます。|Chơi ở công viên.|Play at the park.|公園（　）遊びます。|こうえん（　）あそびます。|で|に,を,へ|で chỉ nơi hành động.|で marks the action location.|公園/で/遊びます。
日本語が分かります。|にほんごがわかります。|Hiểu tiếng Nhật.|Understand Japanese.|日本語（　）分かります。|にほんご（　）わかります。|が|に,へ,で|分かる thường dùng が.|分かる normally takes が.|日本語/が/分かります。
バスを降ります。|バスをおります。|Xuống xe buýt.|Get off the bus.|バス（　）降ります。|バス（　）おります。|を|に,が,へ|を chỉ nơi/phương tiện rời khỏi.|を marks the vehicle left.|バス/を/降ります。
箸でご飯を食べます。|はしでごはんをたべます。|Ăn cơm bằng đũa.|Eat rice with chopsticks.|箸（　）ご飯を食べます。|はし（　）ごはんをたべます。|で|に,を,が|で chỉ công cụ.|で marks the instrument.|箸で/ご飯を/食べます。
学校に行きます。|がっこうにいきます。|Đi đến trường.|Go to school.|学校（　）行きます。|がっこう（　）いきます。|に,へ|を,が,と|に và へ đều chỉ đích/hướng đến.|Both に and へ mark destination/direction.|学校/に/行きます。
７時に起きます。|しちじにおきます。|Dậy lúc 7 giờ.|Get up at seven.|７時（　）起きます。|しちじ（　）おきます。|に|で,を,が|に chỉ thời điểm cụ thể.|に marks a specific time.|７時/に/起きます。
私の本です。|わたしのほんです。|Là sách của tôi.|It is my book.|私（　）本です。|わたし（　）ほんです。|の|で,に,を|の chỉ sở hữu.|の marks possession.|私の/本/です。
朝から晩まで働きます。|あさからばんまではたらきます。|Làm từ sáng đến tối.|Work from morning till night.|朝から晩（　）働きます。|あさからばん（　）はたらきます。|まで|を,が,より|まで chỉ điểm kết thúc.|まで marks the endpoint.|朝から/晩まで/働きます。
コーヒーを飲みたいです。|コーヒーをのみたいです。|Muốn uống cà phê.|I want to drink coffee.|コーヒーを飲み（　）。|コーヒーをのみ（　）。|たいです|てです,ないです,たです|Gốc ます + たいです.|Masu stem + たいです.|コーヒーを/飲みたい/です。
ここで写真を撮ってもいいですか。|ここでしゃしんをとってもいいですか。|Chụp ảnh ở đây được không?|May I take photos here?|ここで写真を撮って（　）か。|ここでしゃしんをとって（　）か。|もいいです|います,からです,はいけません|～てもいいですか dùng để xin phép.|～てもいいですか asks permission.|ここで/写真を/撮っても/いいですか。
手を洗ってから食べます。|てをあらってからたべます。|Rửa tay rồi ăn.|Eat after washing hands.|手を洗って（　）食べます。|てをあらって（　）たべます。|から|まで,より,だけ|～てから: sau khi làm.|～てから means after doing.|手を/洗ってから/食べます。'''.splitlines():
 t,k,vi,en,p,pk,ans,opts,ev,ee,order=line.split('|');add('sentences',t,k,vi,en,fill={'prompt':{'text':p,'kana':pk},'answers':ans.split(','),'distractors':opts.split(','),'explanation':{'vi':ev,'en':ee}},order=order.split('/'))
# Grammar example questions and rules
rules=[('rule-masu','ます','Nhóm 1: hàng う → い + ます; nhóm 2: bỏ る + ます; する→します; 来る→来ます（きます）.','Group 1: u→i + ます; group 2: drop る + ます; する→します; 来る→来ます (きます).'),('rule-te','て','Nhóm 1: うつる→って; むぶぬ→んで; く→いて; ぐ→いで; す→して. 行く→行って. Nhóm 2 bỏ る + て. Nhóm 3 して・来て（きて）.','Group 1: うつる→って; むぶぬ→んで; く→いて; ぐ→いで; す→して. 行く→行って. Group 2 drop る + て. Group 3 して・来て (きて).'),('rule-nai','ない','Nhóm 1: hàng う→あ + ない (う→わ); nhóm 2 bỏ る + ない; する→しない; 来る→来ない（こない）; ある→ない.','Group 1: u→a + ない (う→わ); group 2 drop る + ない; する→しない; 来る→来ない (こない); ある→ない.'),('rule-ta','た','Từ thể て: て→た, で→だ.','From te-form: て→た, で→だ.'),('rule-nakatta','なかった','Bỏ い cuối thể ない + かった.','Replace final い in ない-form with かった.'),('rule-tai','たい','Bỏ ます + たい. Chia như tính từ い.','Replace ます with たい. Inflect like an i-adjective.')]
for id,t,vi,en in rules:add('grammar',t,t,vi,en,tags=['conjugation_rule'])
forms += [('negative','Phủ định thông thường','Plain negative'),('past','Quá khứ thông thường','Plain past'),('past_negative','Phủ định quá khứ','Plain past negative'),('adverb','Dạng trạng từ','Adverbial form')]
data={'schemaVersion':1,'title':{'vi':'Tiếng Nhật mỗi ngày','en':'Japanese every day'},'levels':[{'id':'N5','label':'N5'}], 'categories':[{'id':a,'label':{'vi':b,'en':c}} for a,b,c in cats], 'forms':[{'id':a,'label':{'vi':b,'en':c}} for a,b,c in forms], 'items':items}
from build_course import build_course
data['courseLessons'], course_items = build_course()
data['items'].extend(course_items)
from course_kanji import add_course_kanji
add_course_kanji(data)
data_dir = Path(__file__).with_name('data')
data_dir.mkdir(exist_ok=True)
(data_dir / 'N5.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
from index_data import write_catalog
write_catalog()
print(len(items))
