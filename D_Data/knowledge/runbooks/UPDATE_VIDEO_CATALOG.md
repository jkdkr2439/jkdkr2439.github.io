# Thêm video và bài đọc song ngữ

Nguồn chuẩn danh mục là `D_Data/platform/media/videos.json`. Kênh: https://www.youtube.com/@danhnghiahe. Không sửa HTML đã build hoặc dùng lại seed để ghi đè danh mục.

1. Xác minh URL video và ID 11 ký tự, kiểm tra chưa có trong danh mục. Giữ tiêu đề YouTube gốc trong `youtube_title`; tiêu đề biên tập Việt/Anh nằm trong `display_title`.
2. Lưu thumbnail vào `D_Data/media/assets/images/video-catalog/<youtube_id>/cover.jpg`. Đặt `thumbnail_local` theo đường dẫn này. Không tải video để tạo catalog.
3. Thêm record theo schema hiện có. Dùng URL `https://www.youtube.com/watch?v=<youtube_id>`. Thời lượng tính bằng giây; ngày đăng chưa xác minh để null. `observed_order` quyết định thứ tự, số nhỏ đứng trước. `catalog_status: published` đưa video vào bản build, không tự đăng video lên YouTube.
4. Nếu có script, làm theo `PUBLISH_ARTICLE.md`: bài Việt trong `D_Data/content/posts/YYYY-MM-DD-<slug>.md`, bài Anh trong `D_Data/content/english/<slug>.md` với `slug_key` trùng slug. Bài Việt có `video_id` và `title_en` để bật giao diện đọc song ngữ. Giữ nội dung tác giả; thêm link video, thumbnail, đường dẫn về `/media/`. Tham khảo bài `2026-11-27-llm-quan-nuoc.md`.
5. Đặt `article_slug` khi cả hai bản đã sẵn sàng; chưa có bài để null. Không tạo bài rỗng cho video cũ. Không sao chép lại bài song ngữ đã tồn tại.
6. Chạy `python -B -m P_Process.validation.run_all`, `python -B -m unittest P_Process.tests.test_video_catalog -v`, build site theo runbook xuất bản. Xem catalog, ảnh và bài Việt/Anh trên desktop/mobile. Chỉ xuất bản artifact đã kiểm tra.

Liên kết icon thuộc `D_Data/platform/connect/links.json`. Đổi liên kết tại đây để header trang chủ và catalog dùng cùng nguồn.

Bài video song ngữ dùng chung hàng cho từng cặp đoạn/tiêu đề trên desktop; bên ngắn hơn để trống phần dư. Plugin `video_alignment.rb` kiểm tra cấu trúc block Việt–Anh tương ứng rồi cung cấp số hàng cho CSS subgrid, kể cả khi tắt JavaScript. Nếu cấu trúc hai bản lệch, rà lại cặp dịch trước khi xuất bản; không tự ghép sai đoạn hoặc sửa nội dung tác giả chỉ để vượt kiểm tra. Mobile xếp hai bản lần lượt theo chiều dọc.

Lần nhập 27/11/2026 gồm 24 video, 12 bài mới song ngữ và một bài song ngữ có sẵn. Script nhập `P_Process/tools/prepare_video_launch.py` dành riêng lần nhập này, từ chối ghi đè canonical khác nội dung. Bằng chứng tại `O_Output/reports/video-launch-import.json`; kiểm tra trình duyệt tại `O_Output/reports/video-catalog-browser/`.
