# learn_jp

Ứng dụng học tiếng Nhật N5 bằng HTML, CSS và JavaScript thuần. Dữ liệu hiện có 1.679 mục, hỗ trợ giao diện tiếng Việt và tiếng Anh.

## Chạy local

```bash
python3 -B serve.py
```

Mở http://localhost:8000. Nếu mở trực tiếp `index.html`, có thể dùng nút **Nạp file cấp độ** khi trình duyệt chặn tải dữ liệu.

## Bài học hằng ngày

Chọn chế độ **Bài học hằng ngày**. Nội dung theo trình độ được chia theo thứ tự chủ đề trong dữ liệu, mỗi bài tối đa 10 mục (kho hiện có 173 bài). Chọn lộ trình kho để học dạng này; lộ trình mặc định là khóa học sơ cấp có hội thoại. Có thể chọn bất kỳ bài nào trong danh sách ngày học.

1. Đọc từ/cụm từ, cách đọc, nghĩa, ghi chú và các thể nếu có.
2. Chọn **Luyện tập bài này** để luyện các mục vừa học, toàn bộ nội dung của bài trong khóa học; kho chia nhỏ vẫn tối đa 30 câu.
3. Sau khi luyện xong, chọn **Hoàn thành bài học** để lưu và chuyển đến bài tiếp theo.

Ngày học là thứ tự bài trong lộ trình, không gắn với ngày lịch. Mỗi lần mở chế độ này, ứng dụng gợi ý bài đầu tiên chưa hoàn thành. Các bộ lọc chủ đề, chiều học và thể tạm khóa trong chế độ này.

Tiến độ câu hỏi, bài học và cài đặt được lưu trong trình duyệt. **Xuất progress.json** sao lưu cả tiến độ câu hỏi và bài học. File tiến độ cũ vẫn nhập được và giữ nguyên tiến độ bài học hiện có nếu file không chứa trường `dailyLessons`. **Xóa tiến độ** xóa cả hai loại tiến độ.

## Dữ liệu và mã nguồn

- `index.html`, `style.css`: giao diện.
- `app.js`: chế độ luyện, chấm đáp án, ôn cách quãng và nhập/xuất tiến độ.
- `daily.js`: chia bài học, hiển thị kiến thức và lưu hoàn thành bài.
- `data/N5.json`: nguồn dữ liệu chính của N5, sửa trực tiếp trong file này; schema phiên bản 1.
- `data-manifest.json`: danh sách file cấp độ, được tạo từ thư mục `data`.

## Khóa học sơ cấp và phần nghe

Trong **Bài học hằng ngày → Lộ trình**, chọn **Khóa học sơ cấp có hội thoại** để học theo 25 chủ điểm của Minna no Nihongo Sơ cấp I, ấn bản 2. Mỗi bài hiện có 32–40 mục từ vựng (số lượng theo dữ liệu, không có giới hạn 20 từ), 2 câu ví dụ, ngữ pháp và hội thoại nghe hiểu; tổng cộng 848 lượt từ (779 từ/cụm từ khác nhau), 50 câu ví dụ và 25 hội thoại. Từ vựng là lựa chọn bổ trợ tự biên soạn, không phải danh sách nguyên bản hoặc đầy đủ của sách. Chủ đề gồm giới thiệu, chỉ định, địa điểm, thời gian, đi lại, hoạt động, trao nhận, tính từ, lý do, tồn tại, đếm, so sánh, mong muốn, các thể động từ, khả năng, kinh nghiệm, thể thường và điều kiện. Đây là tài liệu sơ cấp bổ trợ, không khẳng định bao phủ toàn bộ đề thi N5 hoặc thay thế sách.

Nội dung này là bản biên soạn riêng, **không phải toàn bộ nội dung hoặc bản sao Minna no Nihongo**. Không kèm bản thu từ giáo trình. Thông tin và tài liệu chính thức của nhà xuất bản: https://www.3anet.co.jp/np/books/2300/ .

- Nút **Nghe** phát từ/câu bằng giọng tổng hợp tiếng Nhật có trên thiết bị.
- Hội thoại có thể nghe toàn bộ hoặc từng lượt; lời thoại, bản dịch và đáp án nghe được ẩn trong các mục mở rộng.
- Chọn tốc độ 0.7×, 0.85× hoặc 1×; dùng **Dừng nghe** để hủy phát.
- Cần trình duyệt hỗ trợ Web Speech và có giọng tiếng Nhật. Một số giọng cần mạng. Chất lượng và ngữ điệu phụ thuộc thiết bị; đây không phải bản thu của người bản ngữ. Nếu không có giọng Nhật, app hướng dẫn cài giọng và vẫn cho học bằng văn bản.
- Chọn **Kho kiến thức chia nhỏ** để dùng toàn bộ 1.679 mục, hiện chia thành 173 bài. Tiến độ 81 bài cũ được giữ theo mã mục học.

Toàn bộ nội dung nằm trực tiếp trong `data/N5.json`: từ vựng, Kanji, ngữ pháp, ví dụ, hội thoại và dữ liệu chia thể. `audio.js` quản lý giọng đọc. Không có bước sinh dữ liệu từ Python. Kiểm tra logic bằng `node tests/check.cjs` (mô phỏng DOM và speech API; không thay thế kiểm thử âm thanh trên thiết bị thật).

## Dữ liệu theo cấp độ

Mỗi cấp độ là một file riêng trong `data/`, ví dụ `data/N5.json`, `data/N4.json`. Bộ chọn hiển thị tên file bỏ đuôi `.json`. App chỉ tải file của cấp độ đang chọn và tải lại khi đổi cấp độ; không có lựa chọn gộp tất cả cấp độ. Hiện repo có dữ liệu N5.

Thêm file mới theo cùng schema (`schemaVersion`, `levels`, `categories`, `forms`, `items`, tùy chọn `courseLessons`). Đặt tên chỉ gồm chữ Latin, số, dấu gạch ngang hoặc gạch dưới. Tên file quyết định cấp độ hiển thị. Mã `items[].id` và mã bài học phải duy nhất giữa các file để tiến độ không trùng nhau.

- **Chạy local:** `python3 -B serve.py`. Server tự quét `data/*.json` mỗi khi lấy danh sách; thêm/xóa file rồi tải lại trang hoặc bấm **Tải lại dữ liệu gốc** để cập nhật bộ chọn.
- **Host tĩnh** (hoặc dùng `python3 -m http.server 8000`): chạy `python3 -B index_data.py` sau khi thêm/xóa file, rồi đưa cả thư mục `data/` và `data-manifest.json` lên host. Trình duyệt không thể tự liệt kê thư mục trên mọi host tĩnh nên cần danh sách này.
- **Sửa nội dung file JSON đã có:** sửa trực tiếp rồi commit/push. Không cần chạy Python. `index_data.py` chỉ dùng khi thêm/xóa/đổi tên file cấp độ.
- Có thể nạp thủ công một file cấp độ bằng **Nạp file cấp độ** khi học offline. File nạp thủ công chỉ tồn tại trong phiên hiện tại; tải lại dữ liệu gốc sẽ lấy lại danh sách file của dự án.

Kiểm tra: `node tests/check.cjs`, `python3 -B tests/test_catalog.py` và `python3 -B tests/test_course.py`.

### Tiến trình khóa học

Bài 1–14 lần lượt học giới thiệu, chỉ định, địa điểm, giờ, đi lại, hoạt động, công cụ/trao nhận, tính từ, sở thích/lý do, tồn tại, số lượng, so sánh, mong muốn và thể て. Bài 15–25 tách riêng cho phép/trạng thái, nối hành động, thể ない, thể từ điển, thể た, thể thường, ý kiến, bổ nghĩa danh từ, thời điểm/chỉ đường, trao nhận giúp đỡ và điều kiện.

Tham khảo cấu trúc 25 bài và thông tin giáo trình từ nhà xuất bản: https://plus.3anet.co.jp/mnc/contents/ . Nội dung bổ trợ trong app không có nghĩa là đã bao phủ toàn bộ khoảng 1.000 từ của giáo trình.

Mặc định mở tab Từ vựng. Lượt luyện tổng hợp bao gồm toàn bộ từ của bài, 2 câu ví dụ và 8 câu nghĩa/cách đọc Kanji, không cắt còn 30 câu. Nút luyện riêng Kanji có 8 câu và không đánh dấu hoàn thành toàn bài.

Khóa 25 bài dùng mã hoàn thành mới vì nội dung và cách chia bài đã thay đổi. Tiến độ trả lời câu hỏi cũ và kho kiến thức vẫn được giữ, nhưng các bài mở rộng không tự đánh dấu hoàn thành từ khóa 20 bài trước.

### Kanji và bố cục bài học

Mỗi bài có 4 Kanji chọn từ từ vựng của chính bài đó, tổng 100 lượt học với 94 chữ khác nhau. Tab Kanji có nghĩa, âm On/Kun thường gặp và tối đa 2 từ ví dụ kèm nút nghe. Danh sách là phần bổ trợ theo từ vựng, không phải phân bố Kanji chính thức của giáo trình hoặc cam kết các chữ đều thuộc N5. Dữ liệu này nằm trong `courseLessons[].kanji` và các mục `kanji` của `items` trong file JSON cấp độ.

Bài học dùng 5 tab: Từ vựng, Kanji, Ngữ pháp, Câu ví dụ, Nghe hội thoại. Chỉ hiển thị nội dung tab đang chọn. Tab Từ vựng hiển thị toàn bộ từ theo nhiều cột trong vùng cuộn dọc, không chia trang và không cắt bớt từ. Kanji vẫn phân trang trên màn hình nhỏ. Màn hình rộng dùng tối đa 4 cột thẻ, phần ngữ pháp và hội thoại dùng 2 cột. Có thể chuyển tab bằng phím mũi tên, Home và End. Thiết lập bài học được thu gọn khi học hằng ngày; bấm tiêu đề để mở và đổi cấp độ/chế độ.

## Sửa nội dung trực tiếp trong JSON

Chỉnh `data/N5.json` (hoặc file cấp độ tương ứng). Không phải sửa file Python hoặc tạo lại dữ liệu.

- `items`: các mục học. Mỗi mục có `id`, `level`, `category`, `japanese.text`, `japanese.kana`, `meaning.vi`, `meaning.en`; có thể có `conjugations`, `note`, v.v.
- `courseLessons`: các bài học. `itemIds` là danh sách mã mục trong `items` được dùng trong bài. Thêm từ mới vào `items` rồi thêm mã của từ đó vào `itemIds` của bài cần học; danh sách không giới hạn số từ.
- `courseLessons[].rules`: mẫu ngữ pháp và giải thích.
- `courseLessons[].dialogue` và `listening`: hội thoại, câu hỏi và đáp án nghe hiểu.
- `courseLessons[].kanji`: chữ, âm On/Kun, nghĩa, `itemId` và `exampleIds` tham chiếu đến các mục học.

Giữ nguyên mã `id` của mục cũ để bảo toàn liên kết và tiến độ. Nếu chỉ sửa nội dung `N5.json`, commit/push file đó là đủ. Nếu thêm file mới như `N4.json`, chạy `python3 -B index_data.py` rồi commit/push cả file mới và `data-manifest.json`.
