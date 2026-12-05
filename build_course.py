"""Original beginner syllabus; no textbook text or recordings are bundled."""

def build_course():
    lessons, items = [], []

    def lesson(title, rules, words, examples, dialogue, question, answer):
        number = len(lessons) + 1
        ids = []
        for kind, rows in [('word', words), ('sentence', examples)]:
            for n, row in enumerate(rows.split('\n'), 1):
                text, kana, vi, en = row.split('|')
                item_id = f'course-{number:02}-{kind}-{n:02}'
                ids.append(item_id)
                items.append(dict(id=item_id, level='N5', category='vocabulary' if kind=='word' else 'sentences', japanese=dict(text=text,kana=kana), meaning=dict(vi=vi,en=en)))
        turns=[]
        for n, row in enumerate(dialogue.split('\n')):
            text,kana,vi,en=row.split('|')
            turns.append(dict(speaker='A' if n%2==0 else 'B',text=text,kana=kana,meaning=dict(vi=vi,en=en)))
        lessons.append(dict(id=f'course-{number:02}',level='N5',category='grammar',title=dict(vi=title,en=f'Unit {number}: {title}'),rules=[dict(pattern=p,explanation=dict(vi=v,en=e)) for p,v,e in rules],itemIds=ids,dialogue=turns,listening=dict(question=dict(vi=question,en='Listen and answer (Vietnamese): '+question),answer=dict(vi=answer,en=answer))))

    lesson('Giới thiệu bản thân',[
        ('N1 は N2 です','は đọc là wa khi làm trợ từ chủ đề; です kết thúc câu danh từ lịch sự.','は marks a topic; です makes a polite noun statement.'),
        ('N ではありません / N ですか','Phủ định bằng ではありません (hội thoại: じゃありません). Thêm か để hỏi.','Use ではありません for negatives; add か for questions.'),
        ('N1 の N2 / ～も','の nối quan hệ sở thuộc; も nghĩa là cũng, thay は khi cùng thông tin.','の links nouns; も means also.')],
        '私|わたし|Tôi|I\n学生|がくせい|Sinh viên, học sinh|Student\n社員|しゃいん|Nhân viên công ty|Company employee\n大学|だいがく|Đại học|University',
        '私は学生です。|わたしはがくせいです。|Tôi là sinh viên.|I am a student.\n姉も学生です。|あねもがくせいです。|Chị tôi cũng là sinh viên.|My older sister is also a student.',
        'はじめまして。リンです。|はじめまして。りんです。|Rất vui được gặp bạn. Tôi là Linh.|Nice to meet you. I am Linh.\n私は森です。学生ですか。|わたしはもりです。がくせいですか。|Tôi là Mori. Bạn là sinh viên à?|I am Mori. Are you a student?\nはい、大学の学生です。|はい、だいがくのがくせいです。|Vâng, tôi là sinh viên đại học.|Yes, I am a university student.\nよろしくお願いします。|よろしくおねがいします。|Rất mong được giúp đỡ.|It is a pleasure to meet you.', 'Linh làm gì?', 'Sinh viên đại học')
    lesson('Đồ vật và chỉ định',[
        ('これ・それ・あれ','これ gần người nói, それ gần người nghe, あれ xa cả hai; dùng độc lập.','These pronouns refer to things near the speaker, listener, or neither.'),
        ('この・その・あの + N','Các từ này phải đi cùng danh từ: この本, không dùng この độc lập.','These determiners must be followed by a noun.'),
        ('何 / だれ / だれの','何 hỏi vật, だれ hỏi người, だれの hỏi của ai.','Ask what, who, or whose with these question words.')],
        '鍵|かぎ|Chìa khóa|Key\n財布|さいふ|Ví|Wallet\n傘|かさ|Ô|Umbrella\n手帳|てちょう|Sổ tay|Notebook',
        'この鍵は私のです。|このかぎはわたしのです。|Chìa khóa này là của tôi.|This key is mine.\nそれは何ですか。|それはなんですか。|Đó là cái gì?|What is that?',
        'その傘はだれのですか。|そのかさはだれのですか。|Cái ô đó của ai?|Whose umbrella is that?\n私のです。ありがとうございます。|わたしのです。ありがとうございます。|Của tôi. Cảm ơn bạn.|It is mine. Thank you.', 'Cái ô của ai?', 'Của người B')
    lesson('Địa điểm và mua sắm',[
        ('ここ・そこ・あそこ・どこ','Chỉ nơi này, nơi đó, nơi kia và ở đâu. こちら là cách chỉ hướng/nơi lịch sự.','Point to places or ask where; こちら is polite.'),
        ('N は 場所 です','Nói địa điểm của một cơ sở/người trong ngữ cảnh tìm vị trí.','State where something or someone is located.'),
        ('いくら / ～をください','いくら hỏi giá; Nをください để xin hoặc mua một vật.','Ask the price with いくら; request an item with をください.')],
        '売り場|うりば|Quầy bán hàng|Sales area\n入口|いりぐち|Lối vào|Entrance\n地下|ちか|Tầng hầm|Basement\n百円|ひゃくえん|Một trăm yên|One hundred yen',
        'パンの売り場は地下です。|ぱんのうりばはちかです。|Quầy bánh mì ở tầng hầm.|The bread section is in the basement.\nこのパンをください。|このぱんをください。|Cho tôi bánh mì này.|This bread, please.',
        'このパンはいくらですか。|このぱんはいくらですか。|Bánh này bao nhiêu tiền?|How much is this bread?\n二百円です。|にひゃくえんです。|Hai trăm yên.|It is two hundred yen.', 'Bánh giá bao nhiêu?', '200 yên')
    lesson('Giờ và lịch sinh hoạt',[
        ('～時～分 / ～曜日','Học cách đọc giờ, phút, thứ; chú ý よじ, しちじ, くじ và biến âm của 分.','Learn hours, minutes and weekdays, including irregular readings.'),
        ('Vます・ません・ました・ませんでした','Bốn dạng lịch sự: hiện tại/tương lai, phủ định, quá khứ, phủ định quá khứ.','Four polite verb forms: nonpast, negative, past, past negative.'),
        ('時刻 に / ～から～まで','に chỉ mốc giờ cụ thể; から là từ, まで là đến. 今日, 毎日 thường không dùng に.','に marks specific times; から and まで mark endpoints.')],
        '朝|あさ|Buổi sáng|Morning\n夜|よる|Buổi tối|Night\n毎日|まいにち|Mỗi ngày|Every day\n半|はん|Rưỡi, một nửa|Half',
        '毎朝六時半に起きます。|まいあさろくじはんにおきます。|Mỗi sáng tôi dậy lúc 6 giờ rưỡi.|I get up at six thirty every morning.\n昨日は働きませんでした。|きのうははたらきませんでした。|Hôm qua tôi không làm việc.|I did not work yesterday.',
        '明日は何時に起きますか。|あしたはなんじにおきますか。|Mai bạn dậy lúc mấy giờ?|What time will you get up tomorrow?\n七時に起きます。|しちじにおきます。|Tôi dậy lúc 7 giờ.|I will get up at seven.', 'Ngày mai B dậy lúc nào?', '7 giờ')
    lesson('Đi lại',[
        ('場所 に／へ 行きます','に nhấn đích đến; へ (đọc e) nhấn hướng. Đi/đến/về dùng 行く・来る・帰る.','に marks destination; へ marks direction.'),
        ('乗り物 で / 人 と','で chỉ phương tiện, と chỉ người đi cùng. Đi bộ dùng 歩いて.','で marks transport; と marks a companion; 歩いて means on foot.'),
        ('いつ / どこへも行きません','いつ hỏi khi nào. Từ hỏi + も + phủ định biểu đạt không đâu/không ai.','いつ asks when; question word + も with a negative expresses none.')],
        '自転車|じてんしゃ|Xe đạp|Bicycle\n地下鉄|ちかてつ|Tàu điện ngầm|Subway\n週末|しゅうまつ|Cuối tuần|Weekend\n一人で|ひとりで|Một mình|Alone',
        '週末に自転車で海へ行きます。|しゅうまつにじてんしゃでうみへいきます。|Cuối tuần tôi đi biển bằng xe đạp.|I will cycle to the sea this weekend.\n友達と駅へ行きました。|ともだちとえきへいきました。|Tôi đã đi đến ga cùng bạn.|I went to the station with a friend.',
        '日曜日、どこへ行きますか。|にちようび、どこへいきますか。|Chủ nhật bạn đi đâu?|Where will you go on Sunday?\n妹と海へ行きます。|いもうととうみへいきます。|Tôi đi biển với em gái.|I will go to the sea with my younger sister.', 'B đi biển với ai?', 'Em gái')
    lesson('Hoạt động và lời mời',[
        ('N を V / 場所 で V','を (đọc o) đánh dấu đối tượng; で đánh dấu nơi hành động.','を marks an object; で marks the location of an action.'),
        ('Vませんか / Vましょう','ませんか là lời mời; ましょう đề nghị cùng làm.','Invite someone with ませんか; suggest doing something together with ましょう.'),
        ('何を / 何も～ません','何を hỏi làm/ăn/mua gì; 何も kết hợp phủ định để nói không gì cả.','何を asks about an object; 何も with a negative means nothing.')],
        '昼ご飯|ひるごはん|Bữa trưa|Lunch\n写真|しゃしん|Ảnh|Photograph\n読む|よむ|Đọc|Read\n撮る|とる|Chụp ảnh|Take a photograph',
        '図書館で新聞を読みます。|としょかんでしんぶんをよみます。|Tôi đọc báo ở thư viện.|I read newspapers at the library.\n一緒に昼ご飯を食べませんか。|いっしょにひるごはんをたべませんか。|Bạn ăn trưa cùng tôi nhé?|Would you like to have lunch together?',
        '明日、公園で写真を撮りませんか。|あした、こうえんでしゃしんをとりませんか。|Mai cùng chụp ảnh ở công viên nhé?|Shall we take photos at the park tomorrow?\nいいですね。行きましょう。|いいですね。いきましょう。|Hay đấy. Cùng đi nào.|Sounds good. Let us go.', 'Hai người định làm gì?', 'Chụp ảnh ở công viên')
    lesson('Công cụ và trao nhận',[
        ('道具／言語 で','で chỉ công cụ hoặc ngôn ngữ sử dụng.','で marks a tool or language used.'),
        ('人 に あげます／もらいます','あげる: người cho là chủ ngữ; もらう: người nhận là chủ ngữ, に／から chỉ nguồn nhận.','あげる describes giving; もらう describes receiving from someone.'),
        ('もう Vました / まだです','もう + quá khứ hỏi/diễn đạt đã làm xong; まだです là chưa.','もう with a past verb means already; まだです means not yet.')],
        '箸|はし|Đũa|Chopsticks\n贈り物|おくりもの|Quà tặng|Gift\n送る|おくる|Gửi|Send\nもらう|もらう|Nhận|Receive',
        '日本語でメールを書きます。|にほんごでめーるをかきます。|Tôi viết thư điện tử bằng tiếng Nhật.|I write emails in Japanese.\n兄に本をもらいました。|あににほんをもらいました。|Tôi nhận sách từ anh trai.|I received a book from my older brother.',
        'もう母に贈り物を送りましたか。|もうははにおくりものをおくりましたか。|Bạn đã gửi quà cho mẹ chưa?|Have you sent your mother a gift yet?\nいいえ、まだです。明日送ります。|いいえ、まだです。あしたおくります。|Chưa. Mai tôi gửi.|Not yet. I will send it tomorrow.', 'B gửi quà khi nào?', 'Ngày mai')
    lesson('Miêu tả bằng tính từ',[
        ('い形容詞 / な形容詞','い: 高い本; な: 静かな部屋. きれい là tính từ な dù kết thúc bằng い.','Use an i-adjective directly before a noun; add な for na-adjectives.'),
        ('高くない / 静かではありません','Tính từ い bỏ い + くない; tính từ な phủ định như danh từ. いい→よくない.','I-adjectives use くない; na-adjectives use noun-style negatives.'),
        ('とても / あまり～ない / どんな N','とても: rất; あまり + phủ định: không lắm; どんな: loại/như thế nào.','Express very, not very, and ask what kind.')],
        '静か|しずか|Yên tĩnh|Quiet\n広い|ひろい|Rộng|Spacious\n便利|べんり|Tiện lợi|Convenient\n新しい|あたらしい|Mới|New',
        '新しい部屋は広いです。|あたらしいへやはひろいです。|Phòng mới rộng.|The new room is spacious.\nこの町はあまり静かではありません。|このまちはあまりしずかではありません。|Thị trấn này không yên tĩnh lắm.|This town is not very quiet.',
        '新しい部屋はどうですか。|あたらしいへやはどうですか。|Phòng mới thế nào?|How is your new room?\n狭いですが、とても便利です。|せまいですが、とてもべんりです。|Hẹp nhưng rất tiện.|It is small but very convenient.', 'Phòng mới thế nào?', 'Hẹp nhưng tiện lợi')
    lesson('Sở thích, khả năng và lý do',[
        ('N が 好き／上手／分かります','が thường đánh dấu đối tượng của thích, giỏi và hiểu.','が commonly marks what one likes, is good at, or understands.'),
        ('よく・少し・全然～ない','Chỉ mức độ: tốt/nhiều, một chút, hoàn toàn không (kèm phủ định).','Express degree: well, a little, and not at all.'),
        ('文 から / どうして','から nối lý do với kết quả; どうして hỏi vì sao.','から gives a reason; どうして asks why.')],
        '料理|りょうり|Nấu ăn, món ăn|Cooking\n歌|うた|Bài hát|Song\n好き|すき|Thích|Like\n分かる|わかる|Hiểu|Understand',
        '私は料理が好きです。|わたしはりょうりがすきです。|Tôi thích nấu ăn.|I like cooking.\n明日は試験ですから、勉強します。|あしたはしけんですから、べんきょうします。|Vì mai có thi nên tôi học.|I will study because I have an exam tomorrow.',
        '一緒に映画を見ませんか。|いっしょにえいがをみませんか。|Cùng xem phim nhé?|Would you like to watch a film together?\nすみません。明日は試験ですから、勉強します。|すみません。あしたはしけんですから、べんきょうします。|Xin lỗi. Vì mai thi nên tôi học.|Sorry, I have an exam tomorrow, so I will study.', 'Vì sao B không đi xem phim?', 'Ngày mai có thi')
    lesson('Tồn tại và vị trí',[
        ('場所 に N が あります／います','あります cho vật/cây; います cho người và động vật. に chỉ nơi tồn tại.','Use あります for things and plants, います for people and animals.'),
        ('N は 場所 に あります／います','Đưa vật/người đã biết lên làm chủ đề khi hỏi hoặc nói vị trí.','Use は for a known topic when stating its location.'),
        ('上・下・前・後ろ・隣・中 / や～など','Nの + từ vị trí. や liệt kê vài ví dụ, と liệt kê rõ các đối tượng.','Use の with position nouns; や gives a nonexhaustive list.')],
        '隣|となり|Bên cạnh|Next door\n後ろ|うしろ|Phía sau|Behind\n猫|ねこ|Mèo|Cat\n庭|にわ|Vườn|Garden',
        '庭に猫がいます。|にわにねこがいます。|Có mèo trong vườn.|There is a cat in the garden.\n鍵は机の上にあります。|かぎはつくえのうえにあります。|Chìa khóa ở trên bàn.|The key is on the desk.',
        '猫はどこにいますか。|ねこはどこにいますか。|Mèo ở đâu?|Where is the cat?\n椅子の下にいます。|いすのしたにいます。|Ở dưới ghế.|It is under the chair.', 'Mèo ở đâu?', 'Dưới ghế')
    lesson('Số lượng và khoảng thời gian',[
        ('数 + 助数詞','Đếm vật: つ, người: 人, vật mỏng: 枚, máy/xe: 台. Chú ý 一人ひとり・二人ふたり.','Use appropriate counters and learn irregular readings.'),
        ('期間 V / 期間 に 回数','Khoảng thời gian thường không dùng に; に đánh dấu tần suất trên mỗi khoảng.','Durations usually take no に; に marks frequency per period.'),
        ('どのくらい / ～だけ','Hỏi bao lâu/bao nhiêu bằng どのくらい; だけ nghĩa là chỉ.','Ask duration with どのくらい; だけ means only.')],
        '二人|ふたり|Hai người|Two people\n三枚|さんまい|Ba tờ|Three flat objects\n一週間|いっしゅうかん|Một tuần|One week\n二回|にかい|Hai lần|Twice',
        '一週間に二回泳ぎます。|いっしゅうかんににかいおよぎます。|Tôi bơi hai lần mỗi tuần.|I swim twice a week.\n切手を三枚買いました。|きってをさんまいかいました。|Tôi mua ba con tem.|I bought three stamps.',
        '毎日どのくらい勉強しますか。|まいにちどのくらいべんきょうしますか。|Mỗi ngày bạn học bao lâu?|How long do you study every day?\n一時間ぐらいです。|いちじかんぐらいです。|Khoảng một giờ.|About an hour.', 'B học bao lâu mỗi ngày?', 'Khoảng một giờ')
    lesson('Quá khứ và so sánh',[
        ('N／な形容詞 でした / い形容詞 ～かった','Quá khứ: 雨でした, 静かでした, 暑かったです. Phủ định: ではありませんでした / くなかったです.','Nouns and na-adjectives use でした; i-adjectives use かったです.'),
        ('A は B より～ / B より A のほうが～','より chỉ đối tượng làm mốc so sánh. のほうが nhấn lựa chọn hơn.','より marks the comparison standard; のほうが marks the preferred side.'),
        ('A と B と どちら / ～で 何が一番','どちら so sánh hai lựa chọn; 一番 chỉ cao nhất trong phạm vi.','Use どちら for two choices and 一番 for a superlative.')],
        '暖かい|あたたかい|Ấm áp|Warm\n涼しい|すずしい|Mát mẻ|Cool\n春|はる|Mùa xuân|Spring\n秋|あき|Mùa thu|Autumn',
        '昨日は暖かかったです。|きのうはあたたかかったです。|Hôm qua trời ấm.|It was warm yesterday.\n春より秋のほうが好きです。|はるよりあきのほうがすきです。|Tôi thích thu hơn xuân.|I like autumn more than spring.',
        '春と秋とどちらが好きですか。|はるとあきとどちらがすきですか。|Bạn thích xuân hay thu hơn?|Do you prefer spring or autumn?\n秋のほうが好きです。涼しいですから。|あきのほうがすきです。すずしいですから。|Tôi thích thu hơn. Vì trời mát.|I prefer autumn because it is cool.', 'B thích mùa nào hơn?', 'Mùa thu')
    lesson('Mong muốn và mục đích',[
        ('N が欲しい / Vます bỏます + たい','欲しい muốn có vật; たい muốn làm. たい chia giống tính từ い.','欲しい expresses wanting a thing; たい expresses wanting to act.'),
        ('場所 へ Vます bỏます に 行く','に sau gốc ます chỉ mục đích di chuyển: 買いに行く.','A verb stem followed by に indicates the purpose of going.'),
        ('どこか / 何か','Từ hỏi + か diễn đạt một nơi/một thứ chưa xác định.','Question word + か expresses an unspecified place or thing.')],
        '欲しい|ほしい|Muốn có|Want a thing\n休み|やすみ|Ngày nghỉ|Day off\n買い物|かいもの|Mua sắm|Shopping\n飲み物|のみもの|Đồ uống|Drink',
        '新しい自転車が欲しいです。|あたらしいじてんしゃがほしいです。|Tôi muốn có xe đạp mới.|I want a new bicycle.\n駅へ友達を迎えに行きます。|えきへともだちをむかえにいきます。|Tôi đến ga đón bạn.|I will go to the station to meet my friend.',
        '何か飲みたいですか。|なにかのみたいですか。|Bạn muốn uống gì không?|Would you like something to drink?\n冷たいお茶を飲みたいです。|つめたいおちゃをのみたいです。|Tôi muốn uống trà lạnh.|I would like cold tea.', 'B muốn uống gì?', 'Trà lạnh')
    lesson('Thể て và yêu cầu',[
        ('Vて','Nhóm 1: うつる→って, むぶぬ→んで, く→いて, ぐ→いで, す→して; 行く→行って. Nhóm 2 bỏる+て; する→して; 来る→来て.','Learn te-form by verb group, including 行く, する and 来る.'),
        ('Vてください / Vましょうか','てください yêu cầu; ましょうか đề nghị giúp. Chú ý mức độ lịch sự theo hoàn cảnh.','てください requests an action; ましょうか offers help.'),
        ('Vています','Diễn tả hành động đang diễn ra ở thời điểm nói.','Use ています for an action in progress.')],
        '開ける|あける|Mở|Open\n閉める|しめる|Đóng|Close\n待つ|まつ|Chờ|Wait\n手伝う|てつだう|Giúp|Help',
        '窓を開けてください。|まどをあけてください。|Hãy mở cửa sổ.|Please open the window.\n今、夕食を作っています。|いま、ゆうしょくをつくっています。|Giờ tôi đang nấu bữa tối.|I am making dinner now.',
        '荷物を持ちましょうか。|にもつをもちましょうか。|Để tôi mang hành lý giúp nhé?|Shall I carry your luggage?\nありがとうございます。お願いします。|ありがとうございます。おねがいします。|Cảm ơn. Nhờ bạn nhé.|Thank you. Yes, please.', 'A đề nghị giúp việc gì?', 'Mang hành lý')
    lesson('Cho phép, cấm và nối hành động',[
        ('Vてもいい / Vてはいけない','てもいい cho phép; てはいけない cấm. Không dùng câu cấm tùy tiện với người trên.','Express permission with てもいい and prohibition with てはいけない.'),
        ('Vています: trạng thái / 知っています','Còn chỉ thói quen, nghề nghiệp hoặc trạng thái kéo dài. Phủ định của 知っています thường là 知りません.','ています can express ongoing states; the negative of 知っています is usually 知りません.'),
        ('Vて、V / Vてから、V / 形容詞 nối','て nối chuỗi; てから nhấn làm sau khi xong. い→くて, な／N→で để nối miêu tả.','Connect actions with て or てから; connect adjectives with くて or で.')],
        '使う|つかう|Sử dụng|Use\n住む|すむ|Sống, cư trú|Live\n知る|しる|Biết|Know\n明るい|あかるい|Sáng sủa|Bright',
        'ここで写真を撮ってもいいですか。|ここでしゃしんをとってもいいですか。|Tôi chụp ảnh ở đây được không?|May I take photos here?\n手を洗ってから、料理します。|てをあらってから、りょうりします。|Rửa tay xong tôi nấu ăn.|I cook after washing my hands.',
        'このパソコンを使ってもいいですか。|このぱそこんをつかってもいいですか。|Tôi dùng máy tính này được không?|May I use this computer?\nはい、どうぞ。でも、ここで食べてはいけません。|はい、どうぞ。でも、ここでたべてはいけません。|Vâng, mời dùng. Nhưng không được ăn ở đây.|Yes, go ahead. But eating here is not allowed.', 'Ở đây không được làm gì?', 'Ăn')
    lesson('Thể ない và nghĩa vụ',[
        ('Vない','Nhóm 1 đổi hàngう sangあ+ない (う→わ); nhóm 2 bỏる+ない; する→しない; 来る→こない; ある→ない.','Form the negative by verb group; learn irregular forms.'),
        ('Vないでください','Yêu cầu không làm điều gì.','Ask someone not to do something.'),
        ('Vなければなりません / Vなくてもいい','Bỏ い cuối ない để tạo なければなりません (phải) và なくてもいい (không cần).','Express obligation or lack of necessity from the negative stem.')],
        '忘れる|わすれる|Quên|Forget\n薬|くすり|Thuốc|Medicine\n払う|はらう|Trả tiền|Pay\n大切|たいせつ|Quan trọng|Important',
        '明日、薬を飲まなければなりません。|あした、くすりをのまなければなりません。|Ngày mai tôi phải uống thuốc.|I must take medicine tomorrow.\n今日は払わなくてもいいです。|きょうははらわなくてもいいです。|Hôm nay không cần trả tiền.|You do not need to pay today.',
        '明日も来なければなりませんか。|あしたもこなければなりませんか。|Ngày mai tôi cũng phải đến à?|Must I come tomorrow too?\nいいえ、来なくてもいいです。|いいえ、こなくてもいいです。|Không, không cần đến.|No, you do not have to come.', 'Ngày mai A có bắt buộc đến không?', 'Không')
    lesson('Thể từ điển, khả năng và sở thích',[
        ('V辞書形 + ことができます','こと danh từ hóa hành động, できます chỉ có thể làm.','Nominalize a verb with こと to express ability using できます.'),
        ('趣味は V辞書形 + ことです','Diễn đạt sở thích bằng hành động được danh từ hóa.','Describe a hobby with a nominalized action.'),
        ('V辞書形／Nの／期間 + 前に','Trước khi làm V, trước N, hoặc cách đây một khoảng thời gian.','前に expresses before an action or noun, or a period ago.')],
        '趣味|しゅみ|Sở thích|Hobby\n弾く|ひく|Chơi đàn|Play a string or keyboard instrument\n運転|うんてん|Lái xe|Driving\n予約|よやく|Đặt trước|Reservation',
        '私はピアノを弾くことができます。|わたしはぴあのをひくことができます。|Tôi có thể chơi piano.|I can play the piano.\n寝る前に、本を読みます。|ねるまえに、ほんをよみます。|Tôi đọc sách trước khi ngủ.|I read a book before going to bed.',
        '趣味は何ですか。|しゅみはなんですか。|Sở thích của bạn là gì?|What is your hobby?\n写真を撮ることです。|しゃしんをとることです。|Là chụp ảnh.|Taking photographs.', 'Sở thích của B là gì?', 'Chụp ảnh')
    lesson('Thể た, kinh nghiệm và thay đổi',[
        ('Vた / Vたことがあります','Thể た tạo tương tự て: て→た, で→だ. たことがある chỉ kinh nghiệm đã từng.','Form た like て; たことがある expresses experience.'),
        ('Vたり、Vたりします','Liệt kê một số hoạt động tiêu biểu, không nhất thiết theo thứ tự.','List representative actions with たり.'),
        ('い→く／な→に／Nに + なります','Diễn tả trở nên: 暖かくなる, 元気になる, 先生になる.','Use the appropriate adverbial form with なります for change.')],
        '登る|のぼる|Leo|Climb\n掃除|そうじ|Dọn dẹp|Cleaning\n洗濯|せんたく|Giặt giũ|Laundry\n元気|げんき|Khỏe mạnh|Healthy',
        '富士山に登ったことがあります。|ふじさんにのぼったことがあります。|Tôi đã từng leo núi Phú Sĩ.|I have climbed Mount Fuji.\n休みの日は掃除したり、洗濯したりします。|やすみのひはそうじしたり、せんたくしたりします。|Ngày nghỉ tôi dọn nhà, giặt đồ và các việc khác.|On days off I do things like cleaning and laundry.',
        '雪を見たことがありますか。|ゆきをみたことがありますか。|Bạn từng thấy tuyết chưa?|Have you ever seen snow?\nはい、去年北海道で見ました。|はい、きょねんほっかいどうでみました。|Rồi, năm ngoái tôi thấy ở Hokkaido.|Yes, I saw it in Hokkaido last year.', 'B thấy tuyết ở đâu?', 'Hokkaido')
    lesson('Thể thường và truyền đạt ý nghĩ',[
        ('普通形','Động từ: 行く・行かない・行った・行かなかった. N／な: だ・じゃない・だった・じゃなかった. い: 高い・高くない・高かった・高くなかった.','Learn the four plain forms of verbs, nouns and adjectives.'),
        ('普通形 + と思います／と言いました','と trích nội dung suy nghĩ/lời nói. Danh từ và tính từ な khẳng định hiện tại cần だ trước と.','と quotes thoughts or speech; noun and na-adjective statements require だ.'),
        ('普通形 + でしょう？','Xác nhận điều người nói dự đoán người nghe đồng ý. Với N／な hiện tại bỏ だ trước でしょう.','Seek agreement with でしょう; omit だ before it.')],
        '思う|おもう|Nghĩ|Think\n言う|いう|Nói|Say\n試験|しけん|Kỳ thi|Exam\n難しい|むずかしい|Khó|Difficult',
        '明日は雨が降ると思います。|あしたはあめがふるとおもいます。|Tôi nghĩ mai trời mưa.|I think it will rain tomorrow.\n兄は忙しいと言いました。|あにはいそがしいといいました。|Anh tôi nói là bận.|My older brother said he was busy.',
        '明日の試験は難しいと思いますか。|あしたのしけんはむずかしいとおもいますか。|Bạn nghĩ bài thi mai khó không?|Do you think tomorrow’s exam will be difficult?\nいいえ、あまり難しくないと思います。|いいえ、あまりむずかしくないとおもいます。|Không, tôi nghĩ không khó lắm.|No, I think it will not be very difficult.', 'B nghĩ bài thi thế nào?', 'Không khó lắm')
    lesson('Bổ nghĩa, thời điểm và điều kiện',[
        ('普通形 + N / ～とき','Mệnh đề đứng trước danh từ để bổ nghĩa: 昨日買った本. とき cũng là danh từ; Nのとき, な形容詞なとき.','A plain clause modifies a following noun; とき means when.'),
        ('V辞書形 と / 普通形過去 + ら','と thường chỉ hệ quả tự nhiên/lặp lại; たら chỉ nếu/khi điều kiện xảy ra, dùng được với lời mời/yêu cầu.','と expresses regular consequences; たら expresses if or when.'),
        ('Vても / 人が Vてくれます / Vてあげる・もらう','ても: dù có. くれる chỉ ai cho mình; てくれる làm giúp mình; てあげる làm giúp người; てもらう nhận sự giúp đỡ.','ても means even if; giving verbs with て describe favors.')],
        '道|みち|Đường|Road\n曲がる|まがる|Rẽ|Turn\n雨|あめ|Mưa|Rain\n教える|おしえる|Dạy, chỉ dẫn|Teach, tell',
        '昨日買った本を読みます。|きのうかったほんをよみます。|Tôi đọc cuốn sách mua hôm qua.|I will read the book I bought yesterday.\n時間があったら、一緒に散歩しましょう。|じかんがあったら、いっしょにさんぽしましょう。|Nếu có thời gian thì cùng đi dạo nhé.|If you have time, let us take a walk.',
        '雨が降ったら、どうしますか。|あめがふったら、どうしますか。|Nếu mưa thì làm gì?|What will you do if it rains?\n家で本を読みます。|いえでほんをよみます。|Tôi đọc sách ở nhà.|I will read a book at home.', 'Nếu mưa B làm gì?', 'Đọc sách ở nhà')
    english = [
        ('Introducing yourself','What does Linh do?','A university student'),
        ('Objects and demonstratives','Whose umbrella is it?','Speaker B’s'),
        ('Places and shopping','How much is the bread?','200 yen'),
        ('Time and daily routines','When will B get up tomorrow?','At seven'),
        ('Travel and transport','Who will B go to the sea with?','A younger sister'),
        ('Activities and invitations','What will they do?','Take photos at the park'),
        ('Tools and giving','When will B send the gift?','Tomorrow'),
        ('Adjectives','What is the new room like?','Small but convenient'),
        ('Preferences and reasons','Why will B not watch the film?','There is an exam tomorrow'),
        ('Existence and position','Where is the cat?','Under the chair'),
        ('Counting and duration','How long does B study each day?','About an hour'),
        ('Past tense and comparisons','Which season does B prefer?','Autumn'),
        ('Wishes and purpose','What would B like to drink?','Cold tea'),
        ('Te-form and requests','What help does A offer?','Carrying luggage'),
        ('Permission and sequencing','What is not allowed here?','Eating'),
        ('Negative forms and obligations','Must A come tomorrow?','No'),
        ('Ability and hobbies','What is B’s hobby?','Taking photographs'),
        ('Experience and change','Where did B see snow?','In Hokkaido'),
        ('Plain forms and opinions','What does B think about the exam?','It will not be very difficult'),
        ('Modifying nouns, time and conditions','What will B do if it rains?','Read a book at home'),
    ]
    for unit, (title, question, answer) in zip(lessons, english):
        unit['title']['en'] = title
        unit['listening']['question']['en'] = question
        unit['listening']['answer']['en'] = answer
    from course_sequence import expand_course
    return expand_course(lessons, items)
