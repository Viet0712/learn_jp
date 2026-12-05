"""Original companion units following the broad progression of beginner I."""
from copy import deepcopy
from course_vocabulary import VOCABULARY


def expand_course(lessons, items):
    # Split the previously compressed units so that each topic has its own lesson.
    source_order = list(range(14)) + [14, 14, 15, 16, 17, 18, 18, 19, 19, 19, 19]
    titles = {
        15: ('Cho phép và trạng thái', 'Permission and ongoing states'),
        16: ('Nối hành động và miêu tả', 'Sequencing and descriptions'),
        20: ('Thể thường và hội thoại thân mật', 'Plain forms and casual conversation'),
        21: ('Ý kiến và lời nói', 'Opinions and reported speech'),
        22: ('Bổ nghĩa cho danh từ', 'Modifying nouns'),
        23: ('Thời điểm và chỉ đường', 'Time and directions'),
        24: ('Trao nhận sự giúp đỡ', 'Giving and receiving favors'),
        25: ('Điều kiện và nhượng bộ', 'Conditions and concessions'),
    }

    def rule(pattern, vi, en):
        return dict(pattern=pattern, explanation=dict(vi=vi, en=en))

    rules = {
        15: [lessons[14]['rules'][0], lessons[14]['rules'][1], rule('N に勤めています', 'Diễn tả nơi làm việc hiện tại; に chỉ cơ quan, công ty nơi làm việc.', 'Describe current employment; に marks the employer.')],
        16: [rule('Vて、Vて、Vます', 'Nối các hành động theo trình tự. Thì của cả chuỗi được quyết định ở động từ cuối.', 'Connect actions in order; the final verb determines tense.'), rule('Vてから、V', 'Nhấn mạnh làm hành động sau khi hoàn tất hành động trước.', 'Emphasize doing an action after completing another.'), rule('い→くて / な・N→で', 'Nối các đặc điểm: 広くて明るい部屋, 静かで便利な町. いい→よくて.', 'Connect descriptions: 広くて明るい or 静かで便利. いい becomes よくて.'), rule('N1 は N2 が 形容詞', 'Nêu đặc điểm bộ phận: この人は髪が長いです.', 'Describe a feature of a topic: この人は髪が長いです.')],
        20: [lessons[18]['rules'][0], rule('普通体の疑問', 'Trong hội thoại thân mật, thường bỏ か và lên giọng để hỏi: 明日行く？ Không tự ý dùng thể thân mật với người mới gặp.', 'Casual questions often omit か and use rising intonation. Choose the appropriate register.'), rule('名詞・な形容詞と だ', 'Khẳng định dùng 学生だ, 元気だ. Câu hỏi thân mật thường bỏ だ: 学生？ 元気？ Tính từ い không thêm だ.', 'Use だ with noun and na-adjective statements, often omit it in casual questions; never add it to i-adjectives.')],
        21: lessons[18]['rules'][1:],
        22: [rule('普通形 + 名詞', 'Mệnh đề đứng trước danh từ: 昨日買った本. Không thêm の giữa mệnh đề động từ và danh từ.', 'A plain clause precedes the noun it modifies; do not add の after a verb.'), rule('修飾節の主語 + が', 'Trong mệnh đề bổ nghĩa, chủ ngữ thường dùng が: 友達が作った料理.', 'Use が for the subject inside a modifying clause.'), rule('い形容詞 + N / な形容詞な + N / Nの + N', 'Ôn ba cách bổ nghĩa: 長い道, 静かな町, 日本の映画.', 'Review adjective and noun modifiers: 長い道, 静かな町, 日本の映画.')],
        23: [rule('V辞書形／Vた + とき', 'Thể từ điển thường nói lúc hành động chưa hoàn tất; thể た nói lúc đã hoàn tất. Nghĩa cụ thể phụ thuộc ngữ cảnh.', 'Dictionary form often refers to an action not yet completed; た refers to completion, depending on context.'), rule('い形容詞／な形容詞な／Nの + とき', 'Ví dụ: 忙しいとき, 暇なとき, 子供のとき. Không dùng Nだとき.', 'Use 忙しいとき, 暇なとき, 子供のとき; do not use Nだとき.'), rule('V辞書形 と、結果', 'Diễn tả kết quả tự nhiên hoặc quy luật. Không dùng と theo cách này với lời mời, mệnh lệnh hay yêu cầu.', 'と introduces a regular or natural result, not an invitation or command.')],
        24: [rule('人が Nを くれます', 'Người khác cho mình hoặc người phía mình; người cho là chủ ngữ.', 'The subject gives something to the speaker or their group.'), rule('Vてあげる / Vてくれる', 'てあげる: làm giúp ai. てくれる: ai làm giúp mình. Tránh dùng てあげる như lời ban ơn với người trên.', 'Describe doing a favor or someone doing a favor for you; consider politeness.'), rule('人に Vてもらいます', 'Người nhận giúp đỡ là chủ ngữ, に chỉ người làm giúp: 友達に教えてもらいました.', 'The subject receives a favor; に marks the person providing help.')],
        25: [rule('普通形過去 + ら', 'Nếu/khi: 行ったら, 安かったら, 静かだったら, 休みだったら. Dùng được với ý định, lời mời, yêu cầu.', 'Form conditions with the plain past + ら, including intentions and requests.'), rule('Vても / い→くても / な・Nでも', 'Diễn tả dù có điều kiện đó vẫn xảy ra kết quả khác mong đợi: 雨でも行きます.', 'Express a result contrary to expectation with even if.'), rule('もし～たら / いくら～ても', 'もし nhấn giả định; いくら nhấn dù ở mức độ nào. Không nhầm いくら ở đây với câu hỏi giá tiền.', 'もし emphasizes a hypothetical condition; いくら means no matter how much here.')],
    }
    # New examples and dialogues for the topics that used to share one unit.
    material = {
        16: (
            '朝ご飯を食べてから、学校へ行きます。|あさごはんをたべてから、がっこうへいきます。|Ăn sáng xong tôi đến trường.|I go to school after breakfast.\nこの部屋は広くて明るいです。|このへやはひろくてあかるいです。|Phòng này rộng và sáng.|This room is spacious and bright.',
            '朝、何をしますか。|あさ、なにをしますか。|Buổi sáng bạn làm gì?|What do you do in the morning?\nシャワーを浴びてから、朝ご飯を食べます。|しゃわーをあびてから、あさごはんをたべます。|Tôi tắm vòi sen xong rồi ăn sáng.|I shower and then have breakfast.',
            ('B làm gì trước khi ăn sáng?', 'Tắm vòi sen', 'What does B do before breakfast?', 'Takes a shower')),
        20: (
            '明日は休みだ。|あしたはやすみだ。|Ngày mai được nghỉ. (thân mật)|Tomorrow is a day off. (casual)\n昨日は映画を見なかった。|きのうはえいがをみなかった。|Hôm qua tôi không xem phim. (thân mật)|I did not watch a film yesterday. (casual)',
            '明日、暇？|あした、ひま？|Mai rảnh không?|Are you free tomorrow?\nうん。何か予定がある？|うん。なにかよていがある？|Ừ. Có kế hoạch gì à?|Yes. Do you have a plan?\n公園へ行かない？|こうえんへいかない？|Đi công viên không?|Want to go to the park?\nいいね。一緒に行く。|いいね。いっしょにいく。|Hay đấy. Tớ đi cùng.|Sounds good. I will go with you.',
            ('Hai người định đi đâu?', 'Công viên', 'Where do they plan to go?', 'The park')),
        22: (
            '昨日買った本を読みます。|きのうかったほんをよみます。|Tôi đọc cuốn sách mua hôm qua.|I will read the book I bought yesterday.\n眼鏡をかけている人は姉です。|めがねをかけているひとはあねです。|Người đang đeo kính là chị tôi.|The person wearing glasses is my older sister.',
            'どの部屋がいいですか。|どのへやがいいですか。|Bạn muốn phòng nào?|Which room would you like?\n大きい窓がある部屋がいいです。|おおきいまどがあるへやがいいです。|Tôi muốn phòng có cửa sổ lớn.|I would like a room with a large window.',
            ('B muốn phòng như thế nào?', 'Có cửa sổ lớn', 'What kind of room does B want?', 'One with a large window')),
        23: (
            '道に迷ったとき、地図を見ます。|みちにまよったとき、ちずをみます。|Khi lạc đường tôi xem bản đồ.|When I lose my way, I look at a map.\nこのボタンを押すと、ドアが開きます。|このぼたんをおすと、どあがあきます。|Ấn nút này thì cửa mở.|When you press this button, the door opens.',
            '図書館はどこですか。|としょかんはどこですか。|Thư viện ở đâu?|Where is the library?\nこの道をまっすぐ行くと、右にあります。|このみちをまっすぐいくと、みぎにあります。|Đi thẳng đường này thì nó ở bên phải.|Go straight along this road and it is on the right.',
            ('Thư viện nằm bên nào khi đi thẳng?', 'Bên phải', 'Which side is the library on?', 'The right')),
        24: (
            '友達が引っ越しを手伝ってくれました。|ともだちがひっこしをてつだってくれました。|Bạn đã giúp tôi chuyển nhà.|My friend helped me move.\n姉に料理を教えてもらいました。|あねにりょうりをおしえてもらいました。|Tôi được chị dạy nấu ăn.|My older sister taught me to cook.',
            '誰がこの料理を作ってくれましたか。|だれがこのりょうりをつくってくれましたか。|Ai đã nấu món này cho bạn?|Who made this dish for you?\n兄が作ってくれました。|あにがつくってくれました。|Anh trai đã nấu cho tôi.|My older brother made it for me.',
            ('Ai nấu món ăn cho B?', 'Anh trai', 'Who made the dish for B?', 'An older brother')),
        25: (
            '時間があったら、一緒に散歩しましょう。|じかんがあったら、いっしょにさんぽしましょう。|Nếu có thời gian thì cùng đi dạo nhé.|If you have time, let us take a walk.\n雨が降っても、出かけます。|あめがふっても、でかけます。|Dù mưa tôi vẫn ra ngoài.|Even if it rains, I will go out.',
            '雨が降ったら、どうしますか。|あめがふったら、どうしますか。|Nếu mưa thì làm gì?|What will you do if it rains?\n家で本を読みます。|いえでほんをよみます。|Tôi đọc sách ở nhà.|I will read a book at home.',
            ('Nếu mưa B làm gì?', 'Đọc sách ở nhà', 'What will B do if it rains?', 'Read a book at home')),
    }
    lookup = {(i['japanese']['text'], i['japanese']['kana']): i for i in items if i['category']=='vocabulary'}
    result = []
    for number, source in enumerate(source_order, 1):
        unit = deepcopy(lessons[source])
        unit['id'] = f'n5-course-v2-{number:02}'
        unit['lessonNumber'] = number
        unit['reference'] = dict(series='Minna no Nihongo Beginner I', edition=2, lesson=number, content='original companion material')
        if number in titles:
            unit['title'] = dict(zip(('vi', 'en'), titles[number]))
        if number in rules:
            unit['rules'] = deepcopy(rules[number])
        sentence_ids = [id for id in unit['itemIds'] if '-sentence-' in id]
        if number in material:
            examples, dialogue, (qvi, avi, qen, aen) = material[number]
            sentence_ids = []
            for n, row in enumerate(examples.splitlines(), 1):
                text, kana, vi, en = row.split('|')
                item_id = f'n5-course-v2-{number:02}-sentence-{n:02}'
                sentence_ids.append(item_id)
                items.append(dict(id=item_id, level='N5', category='sentences', japanese=dict(text=text, kana=kana), meaning=dict(vi=vi, en=en)))
            unit['dialogue'] = []
            for n, row in enumerate(dialogue.splitlines()):
                text, kana, vi, en = row.split('|')
                unit['dialogue'].append(dict(speaker='A' if n%2==0 else 'B', text=text, kana=kana, meaning=dict(vi=vi, en=en)))
            unit['listening'] = dict(question=dict(vi=qvi, en=qen), answer=dict(vi=avi, en=aen))
        word_ids = []
        for n, row in enumerate(VOCABULARY[number-1].splitlines(), 1):
            text, kana, vi, en = row.split('|')
            key = (text, kana)
            if key not in lookup:
                item = dict(id=f'n5-course-v2-{number:02}-word-{n:02}', level='N5', category='vocabulary', japanese=dict(text=text, kana=kana), meaning=dict(vi=vi, en=en))
                lookup[key] = item
                items.append(item)
            word_ids.append(lookup[key]['id'])
        unit['itemIds'] = word_ids + sentence_ids
        result.append(unit)
    return result, items
