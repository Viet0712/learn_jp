"""Kanji chosen from each companion lesson's vocabulary, with common readings.
Readings are representative, not exhaustive; examples give their word context.
"""
CHARACTERS = [
    '人学生名', '本新聞時', '入出口円', '今毎朝夜', '行来帰駅',
    '食飲読書', '手紙語教', '大小高安', '好歌音楽', '上下左右',
    '一二三人', '春夏秋冬', '海山川休', '開閉電話', '父母兄姉',
    '長短体足', '病院薬痛', '花鳥国日', '旅行年強', '今明昨週',
    '思言勝負', '着部屋家', '道右左橋', '友家親切', '雨雪天気',
]
# character | common on readings | common kun readings | Vietnamese | English
READINGS = '''人|ジン・ニン|ひと|Người|Person
学|ガク|まなぶ|Học|Study
生|セイ・ショウ|いきる・うまれる・なま|Sống, sinh ra|Life, birth
名|メイ|な|Tên|Name
本|ホン|もと|Sách, gốc|Book, origin
新|シン|あたらしい・あらた|Mới|New
聞|ブン・モン|きく・きこえる|Nghe, hỏi|Hear, ask
時|ジ|とき|Thời gian, giờ|Time, hour
入|ニュウ|はいる・いれる|Vào, cho vào|Enter, put in
出|シュツ|でる・だす|Ra, đưa ra|Exit, take out
口|コウ・ク|くち|Miệng|Mouth
円|エン|まるい|Yên, tròn|Yen, round
今|コン|いま|Bây giờ|Now
毎|マイ||Mỗi|Every
朝|チョウ|あさ|Buổi sáng|Morning
夜|ヤ|よる・よ|Đêm|Night
行|コウ・ギョウ|いく・おこなう|Đi, thực hiện|Go, perform
来|ライ|くる|Đến|Come
帰|キ|かえる|Về|Return
駅|エキ||Ga|Station
食|ショク|たべる・くう|Ăn|Eat
飲|イン|のむ|Uống|Drink
読|ドク|よむ|Đọc|Read
書|ショ|かく|Viết|Write
手|シュ|て|Tay|Hand
紙|シ|かみ|Giấy|Paper
語|ゴ|かたる|Ngôn ngữ, kể|Language, tell
教|キョウ|おしえる・おそわる|Dạy, học từ ai|Teach, learn
大|ダイ・タイ|おおきい|To, lớn|Big
小|ショウ|ちいさい・こ|Nhỏ|Small
高|コウ|たかい|Cao, đắt|High, expensive
安|アン|やすい|Rẻ, yên ổn|Cheap, peaceful
好|コウ|すき・このむ|Thích|Like
歌|カ|うた・うたう|Bài hát, hát|Song, sing
音|オン・イン|おと・ね|Âm thanh|Sound
楽|ガク・ラク|たのしい・たのしむ|Âm nhạc, vui|Music, enjoyment
上|ジョウ|うえ・あがる・あげる|Trên, lên|Above, rise
下|カ・ゲ|した・さがる・さげる|Dưới, xuống|Below, descend
左|サ|ひだり|Trái|Left
右|ウ・ユウ|みぎ|Phải|Right
一|イチ・イツ|ひとつ|Một|One
二|ニ|ふたつ|Hai|Two
三|サン|みっつ|Ba|Three
春|シュン|はる|Mùa xuân|Spring
夏|カ・ゲ|なつ|Mùa hè|Summer
秋|シュウ|あき|Mùa thu|Autumn
冬|トウ|ふゆ|Mùa đông|Winter
海|カイ|うみ|Biển|Sea
山|サン|やま|Núi|Mountain
川|セン|かわ|Sông|River
休|キュウ|やすむ・やすみ|Nghỉ|Rest
開|カイ|あける・ひらく・あく|Mở|Open
閉|ヘイ|しめる・しまる・とじる|Đóng|Close
電|デン||Điện|Electricity
話|ワ|はなす・はなし|Nói, câu chuyện|Speak, story
父|フ|ちち|Cha|Father
母|ボ|はは|Mẹ|Mother
兄|ケイ・キョウ|あに|Anh trai|Older brother
姉|シ|あね|Chị gái|Older sister
長|チョウ|ながい|Dài, trưởng|Long, chief
短|タン|みじかい|Ngắn|Short
体|タイ|からだ|Cơ thể|Body
足|ソク|あし・たりる・たす|Chân, đủ|Foot, sufficient
病|ビョウ|やまい・やむ|Bệnh|Illness
院|イン||Viện|Institution
薬|ヤク|くすり|Thuốc|Medicine
痛|ツウ|いたい・いたむ|Đau|Pain
花|カ|はな|Hoa|Flower
鳥|チョウ|とり|Chim|Bird
国|コク|くに|Đất nước|Country
日|ニチ・ジツ|ひ・か|Ngày, mặt trời|Day, sun
旅|リョ|たび|Chuyến đi|Journey
年|ネン|とし|Năm|Year
強|キョウ|つよい・つよまる|Mạnh|Strong
明|メイ・ミョウ|あかるい・あける|Sáng|Bright
昨|サク||Trước (hôm qua)|Previous
週|シュウ||Tuần|Week
思|シ|おもう|Nghĩ|Think
言|ゲン・ゴン|いう・こと|Nói, lời|Say, word
勝|ショウ|かつ|Thắng|Win
負|フ|まける・おう|Thua, gánh|Lose, bear
着|チャク|きる・つく|Mặc, đến|Wear, arrive
部|ブ||Bộ phận|Section
屋|オク|や|Nhà, cửa hàng|House, shop
家|カ・ケ|いえ・や|Nhà, gia đình|House, family
道|ドウ|みち|Đường|Road
橋|キョウ|はし|Cầu|Bridge
友|ユウ|とも|Bạn|Friend
親|シン|おや・したしい|Cha mẹ, thân thiết|Parent, close
切|セツ|きる・きれる|Cắt|Cut
雨|ウ|あめ・あま|Mưa|Rain
雪|セツ|ゆき|Tuyết|Snow
天|テン|あめ・あま|Trời|Heaven, sky
気|キ・ケ||Khí, tinh thần|Air, spirit'''


def add_course_kanji(data):
    readings = {}
    for row in READINGS.splitlines():
        character, on, kun, vi, en = row.split('|')
        readings[character] = dict(character=character, on=on.split('・') if on else [], kun=kun.split('・') if kun else [], meaning=dict(vi=vi, en=en))
    by_id = {item['id']: item for item in data['items']}
    added = set()
    for lesson, characters in zip(data['courseLessons'], CHARACTERS):
        lesson['kanji'] = []
        words = [by_id[id] for id in lesson['itemIds'] if by_id[id]['category']=='vocabulary']
        for character in characters:
            entry = dict(readings[character])
            entry['itemId'] = f'n5-course-kanji-{ord(character):x}'
            entry['exampleIds'] = [word['id'] for word in words if character in word['japanese']['text']][:2]
            if not entry['exampleIds']:
                raise ValueError(f'Kanji {character} has no vocabulary example in {lesson["id"]}')
            lesson['kanji'].append(entry)
            if character not in added:
                added.add(character)
                data['items'].append(dict(id=entry['itemId'], level=lesson['level'], category='kanji', japanese=dict(text=character, kana='・'.join(entry['kun']+entry['on'])), meaning=entry['meaning']))
