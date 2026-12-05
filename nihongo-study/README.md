# 日本語 Study — Japanese learning app

Ứng dụng ôn tiếng Nhật tĩnh, song ngữ Việt–Anh. Không cần tài khoản, thư viện bên ngoài, npm hay backend.

## 1. Chạy ứng dụng

**Cách đơn giản:** giải nén ZIP, mở `index.html`, nhấn **Nạp data.json** và chọn file `data.json` trong cùng thư mục. Trình duyệt có thể chặn tự đọc JSON qua `file://`; nếu vậy, chọn file lại khi mở ứng dụng. Không cần Internet khi chạy theo cách này.

**Cách khuyên dùng:** mở Terminal/CMD trong thư mục dự án:

```sh
python -m http.server 8000
```

Sau đó mở `http://localhost:8000/`. Nếu Windows dùng Python launcher, thay `python` bằng `py`. Ứng dụng tự đọc `data.json`.

## 2. GitHub Pages

1. Tạo repository GitHub (ví dụ `nihongo-study`).
2. Upload **nội dung bên trong** thư mục này vào thư mục gốc của nhánh `main` (để `index.html` ở root).
3. Trong repository, vào Settings → Pages → Build and deployment → Deploy from a branch → `main` → `/ (root)` → Save.
4. Mở URL Pages mà GitHub cung cấp, ví dụ `https://YOUR-USERNAME.github.io/nihongo-study/`.
5. Để cập nhật bài học: sửa `data.json`, commit và tải lại trang. Không cần build.

GitHub Pages là static hosting, không ghi tiến độ của người học lên server. Tiến độ tự lưu bằng localStorage trên từng trình duyệt/origin; xóa dữ liệu trình duyệt hoặc đổi thiết bị có thể mất tiến độ. **Xuất progress.json** để sao lưu; **Nhập tiến độ** để khôi phục (thay thế toàn bộ tiến độ đang có). Không commit file tiến độ cá nhân lên repository công khai. File nhập kiến thức không thay đổi file trên server; nếu muốn cập nhật lâu dài, sửa và commit `data.json`.

## 3. Chế độ học

- Tra cứu: tìm tiếng Nhật, Kana, nghĩa; mở các bảng chia thể.
- Luyện cách đọc: nhập Romaji cho bảng kana, kana cho chữ/ cụm có Kanji. Với Kanji đơn, chấp nhận một trong các cách đọc được liệt kê; một số cách đọc là gốc từ.
- Flashcard: lật thẻ, tự đánh giá nhớ/chưa nhớ.
- Trắc nghiệm và nhập đáp án: chọn chiều Nhật → nghĩa hoặc nghĩa → Nhật. Chấm theo đáp án được lưu, không phải dịch tự do bằng AI. Có thể chọn flashcard nếu có nhiều cách dịch hợp lệ.
- Điền chỗ trống: những câu có trường `fill`, có nhiều đáp án được chấp nhận nếu khai báo.
- Chia động từ/tính từ: chọn thể hoặc tất cả; chấp nhận cả cách viết tự nhiên và kana. Nhóm động từ luyện qua chủ đề Nhóm động từ.
- Xếp câu: chọn các khối theo thứ tự mẫu (tiếng Nhật có thể có trật tự khác cũng hợp ngữ pháp).
- Kiểm tra tổng hợp, ôn câu sai, ôn đến hạn: lấy câu theo bộ lọc; câu sai đến hạn sau 10 phút, câu đúng sau 1/3/7/14/30/60 ngày theo chuỗi đúng. Câu sai có thể ôn ngay qua chế độ riêng.

Mỗi phiên tối đa 30 câu ngẫu nhiên. Đổi bộ lọc/ngôn ngữ bắt đầu phiên mới nhưng giữ tiến độ. Chế độ furigana hiển thị cách đọc trên cả cụm, không tách từng chữ. Xếp câu dùng nguyên khối tiếng Nhật trong JSON. Nội dung học là bộ nền tảng N5 tự biên soạn, không phải danh sách chính thức hay cam kết bao phủ toàn bộ đề JLPT; một số mẫu đánh dấu `bridge` thuộc vùng chuyển tiếp N4.

## 4. Mở rộng JSON (không sửa app.js nếu chỉ thêm nội dung)

`schemaVersion` giữ bằng 1. `levels`, `categories`, `forms` là danh sách metadata; mỗi mục trong `items` có ID **duy nhất, ổn định**, không có dấu hai chấm (chỉ chữ ASCII, số, `_`, `-`). Không tái sử dụng ID cho mục khác vì tiến độ gắn với ID + dạng câu hỏi + thể chia.

Ví dụ thêm N4 vào mảng `levels`:

```json
{"id":"N4","label":"N4"}
```

Thêm mục sau vào mảng `items`:

```json
{
  "id":"n4-grammar-001",
  "level":"N4",
  "category":"grammar",
  "japanese":{"text":"～ながら","kana":"～ながら"},
  "meaning":{"vi":"Vừa làm… vừa…","en":"While doing…"},
  "note":{"vi":"Gốc ます + ながら.","en":"Masu stem + ながら."},
  "examples":[{
    "text":"音楽を聞きながら勉強します。",
    "kana":"おんがくをききながらべんきょうします。",
    "meaning":{"vi":"Vừa nghe nhạc vừa học.","en":"Study while listening to music."}
  }]
}
```

Các trường tùy chọn:

| Trường | Định dạng |
|---|---|
| `tags` | mảng chuỗi tùy ý (metadata) |
| `note` | `{ "vi": "...", "en": "..." }` |
| `verbGroup` | số 1, 2, 3; dùng `category: "verb_groups"` để luyện phân nhóm |
| `adjectiveGroup` | `"i"` hoặc `"na"` |
| `conjugations` | object có key là mã thể trong `forms` và value `{ "text": "...", "kana": "..." }` |
| `answers` | mảng đáp án Romaji cho mục kana |
| `fill` | `{ "prompt": {"text":"...","kana":"..."}, "answers":["に","へ"], "distractors":["を","が","で"], "explanation":{"vi":"...","en":"..."} }` |
| `order` | mảng khối câu theo thứ tự đúng, ví dụ `["水を","飲みます。"]` |
| `examples` | mảng câu ví dụ, cấu trúc giống ví dụ phía trên |

Mỗi mục cần `japanese.text`, `japanese.kana`, `meaning.vi`, `meaning.en`, `level`, `category`, `id`. Dùng UTF-8, không dấu phẩy thừa cuối mảng/object. Để thêm thể chia mới, thêm mã và nhãn song ngữ vào `forms` rồi cung cấp giá trị trong `conjugations` của từng mục; trình luyện tự nhận. Chủ đề mới tự xuất hiện theo `categories` và các mục dữ liệu. Loại bài tập hoàn toàn mới sẽ cần sửa mã JavaScript.

`build_data.py` là script tạo lại bộ dữ liệu N5 gốc, **không cần chạy để sử dụng**. Chạy lại script sẽ ghi đè `data.json`; chỉ dùng nếu muốn khôi phục nguồn dữ liệu ban đầu.

## 5. File dự án

- `index.html`: bố cục
- `style.css`: giao diện responsive, chế độ sáng/tối
- `app.js`: logic học, lọc dữ liệu, chấm bài, tiến độ, giao diện song ngữ
- `data.json`: kho kiến thức độc lập
- `progress.example.json`: mẫu file sao lưu trống
- `.nojekyll`: phục vụ GitHub Pages tĩnh
- `build_data.py`: nguồn tạo bộ dữ liệu ban đầu
