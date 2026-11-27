# Catalog Video và liên kết đầu trang

Spec bàn giao triển khai cho blog Danh Nghĩa Hệ, ngày 27/11/2026. Mục tiêu là nối ba điểm: người đọc blog, video YouTube và bài viết từ kịch bản. Trang chủ đưa **Video** vào vị trí đang hiển thị **Nghiên cứu**; bấm vào mở catalog trong blog. Các liên kết YouTube, Facebook, Substack chuyển lên vùng đầu trang dưới dạng icon; bỏ khối Kết nối bên dưới.

Đã triển khai trong source local ngày 27/11/2026: catalog 24 video, 12 bài mới đủ Việt–Anh và liên kết lại bài song ngữ “Ai lại đi yêu một kẻ đần?” (13 nút Đọc). Theo yêu cầu mới nhất, không tìm hoặc nhập script các video cũ. Chưa xác nhận triển khai production. Nguồn cập nhật từ nay là `D_Data/platform/media/videos.json`; xem runbook `D_Data/knowledge/runbooks/UPDATE_VIDEO_CATALOG.md`.

## Quyết định sản phẩm

1. Ba cửa chính trên trang chủ là **01 Viết**, **02 Sản phẩm**, **03 Video**. Mục Video có mô tả “Video và bài viết đi kèm.”, trạng thái “Mở”, dẫn tới `/media/`.
2. Giao diện tiếng Anh dùng Writing, Products, Videos; mô tả Video là “Videos and companion essays.”.
3. Giữ owner kỹ thuật `media` và route `/media/` vốn có. Không đổi owner `papers` thành media chỉ để thay nhãn. Nghiên cứu tạm ẩn khỏi ba cửa chính, vẫn giữ dữ liệu và route `/papers/` cho tương lai.
4. Catalog liệt kê từng video của kênh, không chỉ hiển thị một link kênh hoặc các playlist. Mỗi video có thumbnail, tiêu đề, thời lượng nếu biết, nút **Xem trên YouTube**, và **Đọc bài** nếu đã có bài xuất bản.
5. Đưa script lên Writing theo quy trình bài viết hiện có. Catalog chỉ tham chiếu bài qua slug, không giữ bản sao nội dung bài.
6. Các icon ở đầu trang dùng đúng ba link đang có trong owner Connect. Bỏ panel Kết nối dưới danh sách cửa chính; dữ liệu link vẫn được tái sử dụng.

## Sơ đồ màn hình và điều hướng

```text
ĐẦU TRANG
Danh Nghĩa Hệ / Kevin T.N.              [YouTube] [Facebook] [Substack]   VI EN
Giới thiệu hiện có

01 Viết                 Mở             Tủ sách hiện có
02 Sản phẩm             Mở
03 Video                Mở
   Video và bài viết đi kèm.

/media/
Video                              Mở kênh YouTube ↗
Các video của Danh Nghĩa Hệ và bài viết đi kèm.
[Tìm video…]                        [Mới nhất]

[thumbnail 16:9]  Tiêu đề            [thumbnail 16:9]  Tiêu đề
thời lượng       Xem trên YouTube   thời lượng       Xem trên YouTube
                 Đọc bài (nếu có)                    Đọc bài (nếu có)
```

Trang chủ giữ nền giấy, serif cho tên mục, đường kẻ mảnh và màu đỏ nhấn như ảnh người dùng gửi. Không thêm hero cao làm phần điều hướng bị đẩy xa xuống dưới. Hàng icon nằm trong vùng header, cùng hàng với điều khiển ngôn ngữ nếu còn đủ chỗ; màn nhỏ chuyển xuống dưới dòng tên tác giả, không che tên hoặc nút VI/EN.

Icon dùng SVG có nhận diện đúng thương hiệu, đồng nhất kích thước quang học khoảng 20–22px, vùng bấm tối thiểu 44×44px, màu mực mặc định và đỏ khi hover/focus. Mỗi link có accessible name theo locale, tooltip, keyboard focus rõ; SVG trang trí aria-hidden. Không dùng chữ “f”, dấu ba gạch và tam giác thay cho bộ icon hoàn chỉnh. Mở mạng xã hội ở tab mới với noopener noreferrer.

Catalog đề xuất hai cột ở desktop, một cột trên điện thoại; chiều rộng nội dung tối đa khoảng 1120px. Thumbnail giữ tỷ lệ 16:9, không crop chữ thumbnail thành khung vuông. Không tự chạy video, không tải 24 iframe. Tiêu đề cho phép xuống dòng, không cắt mất ý bằng ép một dòng. Các nút Xem và Đọc là hai link riêng, không lồng link trong link. Giữ thứ tự ổn định khi chuyển ngôn ngữ.

Ô tìm kiếm lọc tiêu đề gốc và tiêu đề biên tập hiện có; có thể bỏ dấu khi so khớp. Khi chưa có kết quả, hiện “Không tìm thấy video phù hợp” và nút xóa bộ lọc. Không gọi mạng YouTube khi người đọc gõ. Chưa tạo các tag/chủ đề suy đoán để làm bộ lọc rỗng.

## Dữ liệu đã thu thập

- Kênh: https://www.youtube.com/@danhnghiahe
- Tab nguồn: https://www.youtube.com/@danhnghiahe/videos
- `videos.seed.json`: 24 video được lấy từ tab Videos ngày 27/11/2026, đã đi theo continuation tới hết kết quả trả về. Không phải inventory Shorts, livestream, video riêng tư hoặc không công khai.
- `video-links.md`: cùng 24 mục dưới dạng danh sách dễ đọc và bấm.
- `script-map.json`: 12 cặp đối chiếu theo chủ đề với thư mục tập có file Anh–Việt. Đây là các ứng viên cần so với video/bản dựng cuối trước khi tạo bài, không phải chứng nhận script trùng lời đọc đã đăng.
- `social-links.snapshot.json`: snapshot ba link có sẵn. Khi triển khai, nguồn chuẩn vẫn là `D_Data/platform/connect/links.json`, không tạo hai nguồn runtime phải sửa song song.

Tiêu đề YouTube được giữ nguyên, kể cả cách viết hiện tại; không tự sửa nhầm typo, dịch lại hoặc viết SEO mới vào trường gốc. Không lưu số view tĩnh dễ lỗi thời. Ngày đăng chính xác chưa lấy được thì `published_at: null`; không đổi “5 giờ trước” thành một ngày giờ giả định. Lúc chưa có ngày đăng, sắp theo `observed_order` của lần lấy từ tab Mới nhất, không dùng mtime file script.

Trong `D_Data/platform/media/playlists.json` đang có bốn mục “Tuyển tập thứ nhất…” với query `list`. Các video ID đi kèm xuất hiện trong kênh, nhưng điều đó chưa xác minh các playlist ID hoặc tên playlist. Không đưa chúng vào catalog video như bốn playlist đã kiểm chứng. Video dùng URL watch chuẩn chỉ có `v`; playlist là dữ liệu riêng, xác minh riêng.

## Nguồn chuẩn khi triển khai

| Dữ liệu hoặc giao diện | Owner |
|---|---|
| Danh sách video, tên biên tập, thứ tự, trạng thái, liên kết bài | `D_Data/platform/media/videos.json` mới, khởi tạo từ seed |
| Link YouTube, Facebook, Substack | `D_Data/platform/connect/links.json` hiện có |
| Điều hướng và khả năng xuất hiện ở từng vùng | `D_Data/platform/registry/modules.json` và hợp đồng presentation tương ứng |
| Bài Việt | `D_Data/content/posts/YYYY-MM-DD-<slug>.md` |
| Bản Anh | `D_Data/content/english/<slug>.md`, cùng slug_key |
| Ảnh do kênh sở hữu | `D_Data/media/assets/images/video-catalog/<youtube_id>/` |
| Adapter đọc catalog | `I_Input/platform/load_media.mjs` hoặc adapter mới cùng owner |
| Validator/controller Media | `P_Process/platform/media/` |
| Catalog và icon | `D_Display/platform/media/`, `D_Display/platform/connect/`, shell header |
| Sinh route tĩnh | `P_Process/build/build_platform.py` và builder Media riêng nếu cần |

Không chỉnh generated HTML. Không đưa logic catalog vào Writing hoặc nhánh điều kiện YouTube trong lõi chung. Media sở hữu catalog; Writing sở hữu nội dung bài và reader; Connect sở hữu các liên kết ngoài, có thể mount vào header thay vì panel.

## Hợp đồng một video

`youtube_id` là khóa bất biến, duy nhất, phân biệt hoa thường. URL chuẩn là `https://www.youtube.com/watch?v=<youtube_id>`. Chỉ nhận ID 11 ký tự `[A-Za-z0-9_-]`; nếu dán URL ngoài YouTube phải báo lỗi, không tự đổi thành link khác.

Các trường seed:

- `youtube_id`, `youtube_url`, `youtube_title`: thông tin nhận diện và tên nguồn.
- `duration_seconds`: số nguyên dương hoặc null; UI ẩn nếu null.
- `thumbnail_source_url`: nguồn thumbnail quan sát được; lưu provenance, không coi URL có query là tài sản ổn định vĩnh viễn.
- `published_at`: ISO 8601 khi đã xác minh được; hiện null.
- `observed_order`: thứ tự ở lần lấy nguồn này; không tự gọi đó là ngày đăng.
- `article_slug`: null cho đến khi có bài đã xuất bản được xác minh.
- `catalog_status`: hiện `imported`; khi chuẩn bị UI, rà rồi chuyển `published`, `hidden`, `unavailable` theo trường hợp. Các draft không xuất vào catalog công khai.

Trường triển khai bổ sung: `display_title.vi/en` tùy chọn, `summary.vi/en`, `thumbnail_local`, `language`, `playlist_ids`, `last_verified_at`, và `article_slug`. Thiếu tiêu đề dịch thì dùng nguyên tiêu đề gốc; không hiển thị chuỗi rỗng. Thiếu bản bài Anh thì không hiện link EN giả. Dữ liệu đối chiếu chứa đường dẫn ổ đĩa nằm trong tài liệu nội bộ, không xuất vào manifest công khai.

Thumbnail ưu tiên ảnh đã có của chính tập trong workspace, sau khi so với video đã đăng. Nếu lấy ảnh từ nguồn thumbnail YouTube, lưu về owner ảnh trong bước chuẩn bị, ghi nguồn và kiểm tra tỷ lệ. Không tải file video MP4 lên blog. CSP hiện có chỉ cho ảnh self/data nên dùng ảnh local giúp giữ phạm vi hiện tại.

## Chuyển script thành bài đọc

Đọc `D_Data/knowledge/runbooks/PUBLISH_ARTICLE.md` trước khi thêm content. Rà bài đã tồn tại theo tiêu đề, slug và nội dung để nối video vào bài cũ thay vì nhân bản. Nhiều video có thể tham chiếu cùng bài nếu thực sự là các phần của bài đó.

1. Đối chiếu script với bản video cuối và bài gốc; nếu nhiều phiên bản, ghi rõ bản được chọn. Loại chỉ dẫn sân khấu, timing, ghi chú cho renderer ra khỏi bản đọc, giữ ý và giọng tác giả. Không tự viết lại luận điểm.
2. Bài có tiêu đề, mở đầu ngắn, các đề mục theo mạch, nguồn tham khảo nếu script đã có, tác giả Kevin T.N. và liên kết video ở đầu/cuối bài.
3. Nếu bài ban đầu đã tồn tại, giữ ngày xuất bản cũ; cập nhật ngày sửa khi thật sự sửa. Ngày bài mới là ngày xuất bản bài, không giả làm ngày đăng YouTube.
4. Ghép Anh–Việt bằng `slug_key` theo hợp đồng Writing. Không suy ra “title có tiếng Anh” đồng nghĩa có bài dịch Anh hoặc video giọng Anh.
5. Chỉ gắn `article_slug` và bật nút Đọc bài sau khi route bài được build và kiểm tra. URL reader phải do router/registry hiện hành sinh ra; không đoán đường dẫn bài từ tên file.
6. Bản đầu dùng CTA Xem trên YouTube trong bài. Nhúng player chỉ là giai đoạn bổ sung, cần điều chỉnh CSP và layout Writing có chủ đích.

## Thay đổi layout và routing cần thực hiện

Hiện `shell.mjs` append destinations, connect, media trong main; header có tên, giới thiệu và VI/EN. Chuyển vùng mount Connect vào header, thay view panel bằng hàng icon. Bỏ heading/description Kết nối ở phần thân và không chừa khoảng trắng của slot cũ.

Registry hiện mỗi module có một slot và entry. Bản triển khai cần tách dữ liệu cửa điều hướng khỏi vùng mount module, hoặc bổ sung hợp đồng placement rõ để Media vừa có cửa “Video” ở destinations vừa có trang catalog. Không nhân đôi module ID, không đổi entry Media thành destination khiến controller Media mất đường gọi.

Hiện `/media/` chỉ redirect về `/#media`; phải thay bằng trang catalog tĩnh thật, tải trực tiếp và refresh được. Nếu giữ tương thích `/#media`, đưa người đọc đến `/media/` bằng link hoặc xử lý redirect đã kiểm tra. `/connect/` cũ nên dẫn về vùng icon `/#social` có điểm neo và fallback; không trỏ về `/#connect` đã bị bỏ. `/papers/` vẫn là route riêng, không biến thành alias video.

Không cần rail playlist trùng lặp dưới trang chủ khi đã có cửa Video. Khi chuyển Media thành catalog, bỏ rail cũ khỏi homepage hoặc chỉ giữ một preview nhỏ cùng nguồn dữ liệu nếu sau này được yêu cầu. Tủ sách hiện có giữ nguyên hành vi và vị trí.

## SEO và khả năng đọc

Catalog có HTML tĩnh chứa các link thực, title “Video | Danh Nghĩa Hệ”, description riêng và canonical `/media/`. Bài đọc có nội dung văn bản và metadata bài viết theo hợp đồng Writing, được nối nội bộ từ catalog. Sitemap cập nhật với route thực đã build; không đưa placeholder bài chưa có vào sitemap.

Catalog dẫn link ra YouTube không tự trở thành trang xem video được Google lập chỉ mục video. Nếu sau này muốn trang xem riêng, video phải là nội dung chính, có player được Google phát hiện và thumbnail ổn định; không chỉ nút bấm nạp player. Đây là giai đoạn khác với catalog link hiện tại. Tham khảo [Google Video SEO](https://developers.google.com/search/docs/appearance/video), truy cập 27/11/2026.

Chỉ thêm `VideoObject` vào trang thực sự phù hợp và có dữ liệu xác minh được, gồm ngày upload thật; không bịa ngày để đủ schema. Structured data không bảo đảm xuất hiện rich result. Tham khảo [Google Video structured data](https://developers.google.com/search/docs/appearance/structured-data/video), truy cập 27/11/2026. Bản catalog đầu tiên không phụ thuộc iframe và không cần mở CSP ra wildcard.

Mục tiêu đo sau triển khai là người đọc mở bài hoặc bấm sang video. Không hứa tăng view chỉ vì xuất bản script. Nếu bổ sung analytics, dùng sự kiện `video_open` và `companion_article_open` có ID video, không đưa dữ liệu cá nhân hoặc query tìm kiếm nguyên văn vào log.

## Quy trình thêm video lần sau

1. Người dùng đưa URL video mới, hoặc yêu cầu cập nhật từ kênh công khai. Chuẩn hóa ID và so với danh mục.
2. Nếu đã có ID, cập nhật metadata nguồn; giữ nguyên tiêu đề biên tập, slug bài, tags và thứ tự biên tập đã chốt. Nếu ID mới, thêm một record; không ghi đè toàn bộ file bằng kết quả scrape.
3. Xác minh video thuộc kênh, lấy title, thời lượng, thumbnail; trường nào chưa xác minh được để null. Không xóa video cũ chỉ vì một lần tải kênh thiếu nó.
4. Đối chiếu tập local hoặc bài đã có. Chưa có bài thì để article_slug null; vẫn có thể xuất video sau khi record được duyệt đúng.
5. Kiểm tra trùng ID, link, ảnh, route và đổi locale. Chạy gate, build, preview rồi mới chuyển sang bước xuất bản theo workflow repo.

Seed đã được nhập một lần. Từ nay chỉ cập nhật canonical `D_Data/platform/media/videos.json`; các file seed, script-map và video-links trong thư mục spec giữ vai trò bằng chứng lần nhập đầu, không phải nguồn runtime thứ hai. Không chạy lại importer để đồng bộ video mới.

## Tiêu chí nghiệm thu triển khai

- Trang chủ hiển thị Viết / Sản phẩm / Video; bấm Video tới catalog, không mở placeholder Nghiên cứu.
- Icon nằm ở header, đúng ba URL, accessible name đầy đủ và thao tác bàn phím được; không còn panel Kết nối trong main.
- Catalog có đủ record đã chốt, ID không trùng, các link đúng video, thumbnail 16:9; bài chưa có không sinh nút Đọc.
- `/media/` mở trực tiếp được; các route cũ và Writing/Tủ sách không bị hỏng.
- Desktop 1440 và 1920, mobile 390 và 360 không tràn ngang, không che icon/VI-EN, không dồn chữ thumbnail.
- JavaScript lỗi hoặc tắt vẫn có danh sách/link tĩnh cơ bản; không có iframe autoplay hoặc request đồng bộ kênh khi tải trang.
- Không đưa script chưa rà, đường dẫn D:/, dữ liệu scratch hoặc title giả vào public artifact.
- Khi code được thay đổi: chạy `python -B -m P_Process.validation.run_all`, owning tests của Media/Connect/registry/build, rồi build và kiểm tra trình duyệt. Cập nhật các test hiện hard-code slot, route, 4 playlist và REQUIRED_IDS theo hợp đồng mới; không bỏ validator để ép pass.

## Tài liệu triển khai nên mở đầu tiên

- `AGENTS.md`, `D_Data/identity/site.json`, `D_Data/identity/principles.md`, `D_Data/contracts/source-map.json`.
- `D_Display/IPOD.md`, `P_Process/IPOD.md`, `I_Input/IPOD.md`.
- `D_Data/platform/registry/modules.json`, `D_Data/platform/connect/links.json`, `D_Data/platform/media/playlists.json`.
- `D_Display/platform/shell.mjs`, `P_Process/platform/bootstrap.mjs`, `P_Process/build/build_platform.py`.
- `D_Data/knowledge/runbooks/PUBLISH_ARTICLE.md` và hai article template VI/EN.

Hai ảnh clipboard người dùng gửi là reference vị trí và phong cách cho thay đổi này. Không coi ảnh là chỉ dẫn thay đổi dữ liệu bài viết hoặc cấu trúc Tủ sách.
