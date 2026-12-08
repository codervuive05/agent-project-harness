# Project Harness

CLI thiết lập hướng dẫn cục bộ cho AI coding agent, chọn skill và công cụ theo từng dự án. Thư viện có thể lớn; mỗi dự án chỉ cài phần cần, mỗi nhiệm vụ chỉ đọc phần liên quan.

Python 3.10+, không có dependency runtime bên ngoài. Hỗ trợ phần mềm và game. Harness không phải model runtime, sandbox hay trình tự động cài mọi plugin. Dùng agent và tài khoản hiện có.

## Chạy ngay

Từ thư mục checkout:

```powershell
python -m project_harness --project 'D:\CongViec\MyProject' inspect
python -m project_harness --project 'D:\CongViec\MyProject' init
python -m project_harness --project 'D:\CongViec\MyProject' doctor
```

Thư mục dự án phải có sẵn. Các tùy chọn `--project` đứng trước tên lệnh. Hoặc cài CLI bằng Python environment của bạn:

```powershell
python -m pip install -e .
project-harness --project 'D:\CongViec\MyProject' init --modules engineering,verification,tools
```

`init` tự nhận diện một số file stack (Python, JS, React, Expo, Godot, Unity…), không suy luận đầy đủ lĩnh vực. Agent dùng yêu cầu thật để chọn thêm. Với dự án trống, chỉ cài engineering, verification, tools. Cài lại không nhân đôi nội dung.

## Luồng làm việc

1. AI đọc điểm vào trong AGENTS.md → `.harness/router.md`.
2. Đọc hồ sơ dự án và module liên quan, áp dụng prompt kỹ thuật phần mềm theo quy mô nhiệm vụ.
3. Tìm skill qua metadata; đọc skill được chọn rồi bind vào dự án.
4. Dùng một skill dẫn dắt, đọc hỗ trợ khi cần; kiểm tra công cụ thực sự có sẵn.
5. Khi thiếu, thêm module/skill đúng nhu cầu; cập nhật quyết định và bàn giao gọn.

Không nạp tất cả file. Không mặc định lĩnh vực quyết định màu sắc, stack hoặc nhu cầu training. Các chỉ dẫn này được AI thực hiện qua runtime của nó; CLI không thể ép mọi model tuân thủ.

## Lệnh

| Lệnh | Hành vi |
| --- | --- |
| `inspect` | Đọc dấu hiệu stack, đề xuất module; không sửa file |
| `catalog --query design --limit 5` | Tìm metadata skill trong CODEX_HOME/skills, ~/.agents/skills và các thư mục skills của plugin cache |
| `catalog --root <folder>` | Tìm nguồn khác, kể cả thư mục skill do plugin quản lý; không quét credential |
| `init --modules engineering,verification,tools` | Cài tập module cụ thể và điểm vào AGENTS.md |
| `add design,architecture` | Thêm module built-in; không tải package ngoài |
| `bind-skill design-suite --reason "UI coordination"` | Tham chiếu skill đã có; tên trùng cần `--path <SKILL.md>` |
| `bind-tool browser --kind mcp --reason "UI verification"` | Ghi phụ thuộc; không cài, bật hoặc xác thực dịch vụ |
| `route "sửa giao diện"` | Gợi ý đọc theo từ khóa Việt/Anh, báo module thiếu; không tự cài |
| `status` | Xem cấu hình đã chọn |
| `doctor` | Kiểm tra file quản lý, binding, thay đổi skill và một số link tương đối |
| `update` | Cập nhật từ phiên bản CLI đang chạy, không tải bản mới qua mạng |

Các module có sẵn: engineering, architecture, design, ai, game, verification, tools. Module Markdown có thể dùng chung nhiều lĩnh vực; project.md chứa quyết định riêng. Khi thiếu workflow chuyên môn, agent có thể tạo project skill theo cơ chế native thay vì chia vụn module vô hạn.

## Dữ liệu và bảo toàn

- AGENTS.md và .gitignore chỉ thêm/thay khối có marker; nội dung bên ngoài giữ nguyên.
- project.md, source-map.md và handoff.md thuộc người dùng/agent; update không ghi đè.
- Các module/router/capabilities được quản lý bằng hash. Có sửa riêng thì dừng trước khi ghi các file quản lý khác; không có cờ force. Đưa tùy biến vào hồ sơ riêng hoặc tự hòa giải sau khi xem diff.
- `.harness/local/bindings.json` chứa đường dẫn máy và hash skill, bị gitignore. Máy khác cần bind lại. Không sao chép skill của bên thứ ba, không lưu credential.
- Khóa ngăn hai CLI ghi cùng lúc; lock sót sau crash cần kiểm tra PID trước khi xóa. Ghi atomic từng file và preflight xung đột, chưa có giao dịch rollback toàn bộ khi đĩa lỗi giữa chừng. Không dùng đồng thời editor/agent khác để sửa đúng file đang update.
- Metadata parser chỉ hỗ trợ name/description scalar và block thông dụng, không phải YAML parser đầy đủ. Catalog không thực thi skill scripts/hooks.
- `doctor` không chứng minh mọi đường dẫn động, script, account hoặc plugin hoạt động. Kết nối công cụ phải kiểm tra trong runtime.

## Skill đầu vào cho các chat mới

Thư mục `skills/project-harness/` là skill native có thể cài vào thư mục skill của agent. Để tránh phụ thuộc PATH, có thể thêm `local-install.md` bên cạnh với đường dẫn checkout và lệnh chạy local. Không đưa đường dẫn cá nhân đó lên Git. Skill này giúp discovery; AGENTS.md trong từng dự án là điểm vào bền vững khi host đọc nó. Host khác có thể cần adapter riêng; bản đầu không sửa cấu hình Claude/Gemini tự động.

## Kiểm chứng

```powershell
python -m unittest discover -s tests -v
```

CI chạy các test trên Windows/Linux, Python 3.10/3.13. Test bảo toàn file, cài lặp, chọn module, metadata, skill drift, xung đột và schema. Chưa có số đo token thực tế hay thử nghiệm dài hạn với nhiều model. `route` là gợi ý từ khóa; agent vẫn phải hiểu ý định người dùng.

Xem [nguồn và kiến trúc](docs/architecture.md). Không tự động publish dự án hoặc cài phụ thuộc có phí.
