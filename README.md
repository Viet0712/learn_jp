# learn_jp

Ứng dụng học tiếng Nhật N5 bằng HTML, CSS và JavaScript thuần. Dữ liệu hiện có 873 mục, hỗ trợ giao diện tiếng Việt và tiếng Anh.

## Chạy local

```bash
python3 -B serve.py
```

Mở http://localhost:8000. Nếu mở trực tiếp `index.html`, có thể dùng nút **Nạp file cấp độ** khi trình duyệt chặn tải dữ liệu.

## Bài học hằng ngày

Chọn chế độ **Bài học hằng ngày**. Nội dung theo trình độ được chia theo thứ tự chủ đề trong dữ liệu, mỗi bài tối đa 10 mục (kho hiện có 93 bài). Chọn lộ trình kho để học dạng này; lộ trình mặc định là khóa học sơ cấp có hội thoại. Có thể chọn bất kỳ bài nào trong danh sách ngày học.

1. Đọc từ/cụm từ, cách đọc, nghĩa, ghi chú và các thể nếu có.
2. Chọn **Luyện tập bài này** để luyện các mục vừa học, tối đa 30 câu.
3. Sau khi luyện xong, chọn **Hoàn thành bài học** để lưu và chuyển đến bài tiếp theo.

Ngày học là thứ tự bài trong lộ trình, không gắn với ngày lịch. Mỗi lần mở chế độ này, ứng dụng gợi ý bài đầu tiên chưa hoàn thành. Các bộ lọc chủ đề, chiều học và thể tạm khóa trong chế độ này.

Tiến độ câu hỏi, bài học và cài đặt được lưu trong trình duyệt. **Xuất progress.json** sao lưu cả tiến độ câu hỏi và bài học. File tiến độ cũ vẫn nhập được và giữ nguyên tiến độ bài học hiện có nếu file không chứa trường `dailyLessons`. **Xóa tiến độ** xóa cả hai loại tiến độ.

## Dữ liệu và mã nguồn

- `index.html`, `style.css`: giao diện.
- `app.js`: chế độ luyện, chấm đáp án, ôn cách quãng và nhập/xuất tiến độ.
- `daily.js`: chia bài học, hiển thị kiến thức và lưu hoàn thành bài.
- `build_data.py`: nội dung nguồn và quy tắc chia thể; chạy `python3 build_data.py` để tạo lại `data/N5.json` và danh sách cấp độ.
- `data/N5.json`: dữ liệu cấp độ N5, schema phiên bản 1.
- `data-manifest.json`: danh sách file cấp độ, được tạo từ thư mục `data`.

## Khóa học sơ cấp và phần nghe

Trong **Bài học hằng ngày → Lộ trình**, chọn **Khóa học sơ cấp có hội thoại** để học 20 bài tự biên soạn: giải thích ngữ pháp, 80 mục từ vựng, 40 câu ví dụ, 20 hội thoại và câu hỏi nghe hiểu. Chủ đề gồm giới thiệu, chỉ định, địa điểm, thời gian, đi lại, hoạt động, trao nhận, tính từ, lý do, tồn tại, đếm, so sánh, mong muốn, các thể động từ, khả năng, kinh nghiệm, thể thường và điều kiện. Đây là tài liệu sơ cấp bổ trợ, không khẳng định bao phủ toàn bộ đề thi N5 hoặc thay thế sách.

Nội dung này là bản biên soạn riêng, **không phải toàn bộ nội dung hoặc bản sao Minna no Nihongo**. Không kèm bản thu từ giáo trình. Thông tin và tài liệu chính thức của nhà xuất bản: https://www.3anet.co.jp/np/books/2300/ .

- Nút **Nghe** phát từ/câu bằng giọng tổng hợp tiếng Nhật có trên thiết bị.
- Hội thoại có thể nghe toàn bộ hoặc từng lượt; lời thoại, bản dịch và đáp án nghe được ẩn trong các mục mở rộng.
- Chọn tốc độ 0.7×, 0.85× hoặc 1×; dùng **Dừng nghe** để hủy phát.
- Cần trình duyệt hỗ trợ Web Speech và có giọng tiếng Nhật. Một số giọng cần mạng. Chất lượng và ngữ điệu phụ thuộc thiết bị; đây không phải bản thu của người bản ngữ. Nếu không có giọng Nhật, app hướng dẫn cài giọng và vẫn cho học bằng văn bản.
- Chọn **Kho kiến thức chia nhỏ** để dùng toàn bộ 873 mục, hiện chia thành 93 bài. Tiến độ 81 bài cũ được giữ theo mã mục học.

`build_course.py` là nguồn nội dung khóa học; `audio.js` quản lý giọng đọc. Tạo lại dữ liệu bằng `python3 build_data.py`. Kiểm tra logic bằng `node tests/check.cjs` (mô phỏng DOM và speech API; không thay thế kiểm thử âm thanh trên thiết bị thật).

## Dữ liệu theo cấp độ

Mỗi cấp độ là một file riêng trong `data/`, ví dụ `data/N5.json`, `data/N4.json`. Bộ chọn hiển thị tên file bỏ đuôi `.json`. App chỉ tải file của cấp độ đang chọn và tải lại khi đổi cấp độ; không có lựa chọn gộp tất cả cấp độ. Hiện repo có dữ liệu N5.

Thêm file mới theo cùng schema (`schemaVersion`, `levels`, `categories`, `forms`, `items`, tùy chọn `courseLessons`). Đặt tên chỉ gồm chữ Latin, số, dấu gạch ngang hoặc gạch dưới. Tên file quyết định cấp độ hiển thị. Mã `items[].id` và mã bài học phải duy nhất giữa các file để tiến độ không trùng nhau.

- **Chạy local:** `python3 -B serve.py`. Server tự quét `data/*.json` mỗi khi lấy danh sách; thêm/xóa file rồi tải lại trang hoặc bấm **Tải lại dữ liệu gốc** để cập nhật bộ chọn.
- **Host tĩnh** (hoặc dùng `python3 -m http.server 8000`): chạy `python3 -B index_data.py` sau khi thêm/xóa file, rồi đưa cả thư mục `data/` và `data-manifest.json` lên host. Trình duyệt không thể tự liệt kê thư mục trên mọi host tĩnh nên cần danh sách này.
- `python3 -B build_data.py` chỉ tạo lại N5 và cập nhật danh sách, giữ nguyên các file cấp độ khác.
- Có thể nạp thủ công một file cấp độ bằng **Nạp file cấp độ** khi học offline. File nạp thủ công chỉ tồn tại trong phiên hiện tại; tải lại dữ liệu gốc sẽ lấy lại danh sách file của dự án.

Kiểm tra: `node tests/check.cjs` và `python3 -B tests/test_catalog.py`.
