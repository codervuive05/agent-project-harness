# Project Harness

## Repo Onboarding & Task Routing 1.0.0

**VI** · Khi đổi chat giữa chừng, agent mới thường phải tìm lại quy tắc dự án, source đã sửa và lệnh test. Skill này giúp Codex, Claude Code và Gemini/Antigravity đọc đúng hướng dẫn của repo, tìm phần code liên quan và để lại một ghi chú có kết quả kiểm chứng để phiên sau tiếp tục.

**EN** · Switching chats mid-project can mean rediscovering repository rules, changed code, and test commands. This skill helps Codex, Claude Code, and Gemini/Antigravity find the relevant instructions and code, then leave a task note with verification results for the next chat.

**VI** · Gói Markdown này chạy bằng công cụ sẵn có của agent. Bạn có thể cài riêng skill. Project Harness CLI là tùy chọn cho những dự án muốn dùng bộ lệnh quản lý context và kiểm chứng.

**EN** · This Markdown package uses your agent's existing tools. You can install the skill on its own. The Project Harness CLI is optional for projects that want its context and verification commands.

### Cài đặt cho mọi dự án / Install for all projects

**VI** · Tải ZIP từ [Release 1.0.0](https://github.com/codervuive05/project-harness/releases/tag/skill-v1.0.0), giải nén vào một thư mục tên `repo-onboarding-task-routing` rồi chép cả thư mục vào vị trí của agent bên dưới. Nếu dùng Git, chạy lệnh dưới đây rồi lấy thư mục `project-harness-1.0.0/skills/repo-onboarding-task-routing/`.

**EN** · Download the ZIP from [Release 1.0.0](https://github.com/codervuive05/project-harness/releases/tag/skill-v1.0.0), extract it into a folder named `repo-onboarding-task-routing`, and copy that folder to your agent's skill directory below. Git users can run this command and copy `project-harness-1.0.0/skills/repo-onboarding-task-routing/`.

```bash
git clone --branch skill-v1.0.0 https://github.com/codervuive05/project-harness.git project-harness-1.0.0
```

| Agent | Thư mục cấp tài khoản / User skill directory |
| --- | --- |
| Codex | `~/.agents/skills/` |
| Claude Code | `~/.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` hoặc / or `~/.agents/skills/` |
| Google Antigravity | `~/.gemini/config/skills/` |

**VI** · Trên Windows, `~` là `%USERPROFILE%`. Tạo thư mục đích nếu chưa có. Kiểm tra `SKILL.md` và thư mục `references/` nằm ngay trong `repo-onboarding-task-routing/`, rồi mở chat mới ở repo bạn muốn làm việc. Nếu đã có bản cũ, lưu bản đó ở ngoài thư mục skill trước khi thay để agent chỉ thấy một bản.

**EN** · On Windows, `~` is `%USERPROFILE%`. Create the destination if needed. Make sure `SKILL.md` and the `references/` folder are directly inside `repo-onboarding-task-routing/`, then start a new chat in your project. If you have an older version, back it up outside the skill directory before replacing it so the agent finds one copy.

### Thử trên một dự án / Try it on a project

**VI** · Bắt đầu bằng một tác vụ đủ nhỏ để kiểm tra được. Ví dụ, nhờ agent rà một luồng đang lỗi, báo cụ thể kết quả rồi để lại bước tiếp theo.

**EN** · Start with a task small enough to verify. For example, ask the agent to investigate a failing flow, report what it observed, and leave the next step.

> **VI** · Dùng `repo-onboarding-task-routing` để đọc quy tắc của repo, tìm source và test liên quan đến lỗi tôi mô tả. Chạy kiểm tra phù hợp, ghi rõ kết quả và phần chưa kiểm tra, rồi để lại một ghi chú bàn giao. Chỉ sửa code nếu tôi yêu cầu.

> **EN** · Use `repo-onboarding-task-routing` to read the repo rules and locate the code and tests for the issue I describe. Run the relevant checks, record the results and gaps, and leave one handoff note. Edit code only if I ask.

> **VI** · Trong chat mới: Dùng `repo-onboarding-task-routing` để đọc ghi chú bàn giao của tác vụ này. So sánh với source hiện tại, kiểm tra lại phần bị ảnh hưởng và tiếp tục bước còn mở.

> **EN** · In a new chat: Use `repo-onboarding-task-routing` to read the handoff note for this task. Compare it with the current source, rerun the affected checks, and pick up the next open step.

### Kết quả thử và phản hồi / Pilot results and feedback

<!-- skill-release-notes:start -->
**VI** · Repo Onboarding & Task Routing 1.0.0 giúp agent tìm đúng quy tắc, source và kiểm thử của dự án, rồi để lại một ghi chú đủ để chat mới tiếp tục. Trong bài thử ba lượt trên một repo Python giả lập gồm 8 module, workflow của bản này đạt 25/25 nhóm kiểm tra cuối và 2/2 lần bàn giao sang agent mới.

**EN** · Repo Onboarding & Task Routing 1.0.0 helps coding agents find the relevant project rules, code, and tests, then leave one task note for the next chat. In a three-round pilot on a synthetic eight-module Python repo, this workflow passed all 25 final check groups and both fresh-agent handoffs.

**VI** · Thử skill trên một repo của bạn. Nếu thấy hữu ích, hãy [star dự án](https://github.com/codervuive05/project-harness) để theo dõi. Bạn có thể [fork repo](https://github.com/codervuive05/project-harness/fork) để thử thay đổi trên bản riêng và [gửi phản hồi](https://github.com/codervuive05/project-harness/issues/new) kèm tên agent, phiên bản và bước tái hiện.

**EN** · Try the skill on one of your repositories. If it helps, [star the project](https://github.com/codervuive05/project-harness) to follow it. You can [fork the repo](https://github.com/codervuive05/project-harness/fork) to experiment on your own copy and [share feedback](https://github.com/codervuive05/project-harness/issues/new) with your agent name, version, and steps to reproduce.
<!-- skill-release-notes:end -->

**VI** · Bài thử trên đo một workflow cụ thể. Hiệu quả trên repo khác phụ thuộc vào nhiệm vụ, model và công cụ kiểm thử.

**EN** · The pilot measured one workflow. Results on other repositories depend on the task, model, and available checks.

### File nào đưa lên Git / What belongs in Git

**VI** · Commit source, test, tài liệu dùng chung, `AGENTS.md`, cấu hình tái lập và các ghi chú dự án đã rà nội dung. Giữ bản cài cá nhân, đường dẫn máy, log thô, phiên chạy, dữ liệu kiểm thử tạm, secret và gói build ở local. Đặt dữ liệu riêng của harness trong `.harness/local/` hoặc `.repo-route/local/`. ZIP phát hành nằm trong mục Assets của GitHub Release.

**EN** · Commit source, tests, shared documentation, `AGENTS.md`, reproducible configuration, and reviewed project notes. Keep personal installs, machine paths, raw logs, sessions, temporary fixtures, secrets, and build packages local. Put private harness files in `.harness/local/` or `.repo-route/local/`. The release ZIP belongs in the GitHub Release assets.

## Project Harness CLI

Version 0.5.0 sửa việc dừng tiến trình con, giữ phân vai skill trong context, kiểm tra boolean gọi skill và kiểm tra nơi lưu báo cáo trước khi chạy lệnh. Bổ sung mẫu bằng chứng theo tiêu chí, hồ sơ game tùy chọn và lệnh đọc bản bàn giao. Context vẫn nạp có chọn lọc; source theo đoạn vẫn được đối chiếu hash trước khi dùng lại.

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
2. Đọc phần hồ sơ và hướng dẫn liên quan. Với sửa nhỏ, kiểm tra phạm vi, đọc source cần thiết và chạy ca tập trung. Dùng hợp đồng khi nhiệm vụ cần phối hợp nhiều phần, bổ sung công cụ hoặc bàn giao qua chat.
3. Tìm skill qua metadata; đọc skill được chọn rồi bind vào dự án.
4. Dùng một skill dẫn dắt, đọc hỗ trợ khi cần; kiểm tra công cụ thực sự có sẵn.
5. Khi thiếu, thêm module/skill đúng nhu cầu; cập nhật quyết định và bàn giao gọn.

Không nạp tất cả file. Không mặc định lĩnh vực quyết định màu sắc, stack hoặc nhu cầu training. Các chỉ dẫn này được AI thực hiện qua runtime của nó; CLI không thể ép mọi model tuân thủ.

## Từ yêu cầu đến thực thi

Người dùng chỉ cần nêu yêu cầu. AI dùng skill đầu vào để thực hiện quy trình sau, không bắt người dùng tự viết JSON:

```powershell
python harness.py --project 'D:\CongViec\MyProject' draft upload-feedback --request 'Sửa thông báo lỗi tải ảnh, giữ giao diện hiện tại'
python harness.py --project 'D:\CongViec\MyProject' recommend --facets ui --mode fix
# AI đọc skill ứng viên, điền acceptance/constraints/modules/skills/tools/read_files trong draft.
python harness.py --project 'D:\CongViec\MyProject' apply-task 'D:\CongViec\MyProject\.harness\local\plans\upload-feedback.json'
python harness.py --project 'D:\CongViec\MyProject' context --session chat-001
```

Xem [schema và quy trình cho AI](skills/project-harness/task-workflow.md), [ví dụ tải ảnh](examples/scan-task.json), [ví dụ game](examples/game-task.json). `apply-task` thêm phần thiếu và tạo prompt theo nhiệm vụ thật; giữ các module cũ nhưng chỉ các module của nhiệm vụ đang hoạt động được đưa vào context. Có thể áp dụng lại task JSON đã lưu để tiếp tục nhiệm vụ trước đó.

`context` trả receipt cho mỗi file. Chỉ sau khi đã đọc, AI gửi `--ack 'key@sha256'` để lần kế tiếp trong cùng phiên không nhận lại nội dung không đổi. File quá ngân sách được liệt kê rõ, chưa coi là đã đọc; dùng `--only <key> --budget <bytes>` để đọc tiếp. Chat mới hoặc sau compaction phải có session mới hay `--reset`.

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
| `update` | Cập nhật hướng dẫn và prompt nhiệm vụ hiện hành từ CLI đang chạy; không tải bản mới qua mạng |
| `inventory` | Kiểm kê metadata/cấu trúc entry point ra file local; phân biệt policy đã đọc với kiểm kê tĩnh |
| `recommend --facets ui --mode refine --brief` | Đề xuất ứng viên kèm lý do, đường dẫn và vấn đề phát hiện. Bỏ `--brief` để xem thêm mô tả từ catalog |
| `draft ID --request ...` | Tạo bản nhiệm vụ local để AI điền từ yêu cầu thật |
| `apply-task <plan.json>` | Kiểm tra hồ sơ, một lead skill, đường dẫn và phụ thuộc; thêm phần cần và tạo prompt nhiệm vụ |
| `context --session ID` | Trả nội dung chọn lọc, byte budget, receipt và trạng thái công cụ theo phiên |
| `excerpt PATH --start N --end M --reason ...` | Đọc đoạn source, trả selection để AI thêm vào `read_ranges`; không sửa file |
| `record decision KEY --text ... --evidence ...` | Ghi quyết định có nguồn; progress/evidence/source cập nhật theo key, không nối vô hạn |
| `observe-tool NAME --session ID --status available --evidence ...` | Lưu quan sát thực tế của agent; không biến thành quyền hay kết nối vĩnh viễn |
| `check <checks.json> [--execute]` | Xem hoặc chạy lệnh kiểm chứng cụ thể. `cwd` tùy chọn tính từ gốc repo; mặc định là `.`. Báo cáo local lưu thư mục và kết quả từng lệnh |
| `scaffold evidence` | Tạo `.harness/evidence/<active-task>.json` với từng tiêu chí ở trạng thái `Not run`; giữ nguyên file đã có |
| `scaffold game` | Tạo `game-design.md` và `assets.json` trong `.harness` khi cần; không ghi đè |
| `handoff` | Xuất JSON gồm mục tiêu, tiêu chí, ghi chú bàn giao và bằng chứng của task hiện tại; không sửa file |

Các module có sẵn: engineering, architecture, design, ai, game, verification, tools. Module Markdown có thể dùng chung nhiều lĩnh vực; project.md chứa quyết định riêng. Khi thiếu workflow chuyên môn, agent có thể tạo project skill theo cơ chế native thay vì chia vụn module vô hạn.

### Đọc source theo nhiệm vụ

Khi đã xác định khoảng dòng qua tìm kiếm, ghi `path`, `start`, `end`, `reason` vào `read_ranges` và chạy `apply-task PLAN --pin-ranges --session CHAT-ID` để áp dụng và lấy context trong một lệnh. Có thể đặt ngân sách bằng `--budget`. CLI tính hash cho đoạn mới và kiểm tra hash có sẵn. Với `tools`, dùng `cli` cho lệnh terminal, `plugin` hoặc `mcp`. Nếu không cần đăng ký công cụ, để `tools: []`.

`read_files` vẫn đọc toàn file. Trường tùy chọn `read_ranges` chứa các object `{path, start, end, sha256, reason}` do lệnh `excerpt` tạo: dòng bắt đầu/kết thúc tính từ 1, bao gồm hai đầu; hash SHA-256 của toàn file. AI tìm vị trí bằng search, đọc và đánh giá đoạn cùng các dependency cần thiết rồi áp dụng hồ sơ. Sau khi đã đọc đủ, dùng `apply-task PLAN --pin-ranges` để lưu cho lượt sau mà không phát lại toàn bộ payload trong lượt hiện tại. Không liệt kê trùng file đầy đủ và đoạn, hoặc các đoạn chồng nhau.

Nếu file đổi ở bất kỳ đâu, `context` báo lỗi trước khi dùng lại đoạn, kể cả đã ack; AI phải xem thay đổi và chọn lại phạm vi hoặc đọc toàn file. Không tự cập nhật hash hay âm thầm cắt đoạn ngoài file. Context có path, khoảng dòng, lý do và cờ partial; `--only` nhận key dạng `src/file.js#L10-L30`. File nhỏ hoặc dependency chưa rõ nên đọc đầy đủ. Hướng dẫn AGENTS/SKILL và .harness phải đọc đầy đủ.

Nhiều đoạn trong cùng file được gom thành một kết quả để giảm metadata lặp; dấu `--- lines N-M ---` phân biệt đoạn, không phải code gốc. Key khi đó có dạng `src/file.js#L1-L10,L40-L50`.

Cơ chế này giảm nội dung đưa vào model, không giảm I/O: CLI vẫn đọc toàn file để kiểm hash. Search/chuẩn bị selection và metadata JSON vẫn tốn nội dung; số byte đoạn code không phải tổng token. Đây là lựa chọn do AI thực hiện, chưa có parser tự chứng minh dependency đầy đủ. `apply-task` lưu hồ sơ có đoạn source dưới schema 2 để CLI cũ từ chối thay vì bỏ qua source; cần CLI 0.3.0 trở lên. Task schema 1 vẫn được hỗ trợ.

## Dữ liệu và bảo toàn

- AGENTS.md và .gitignore chỉ thêm/thay khối có marker; nội dung bên ngoài giữ nguyên.
- project.md, source-map.md và handoff.md thuộc người dùng/agent; update không ghi đè.
- Các module/router/capabilities được quản lý bằng hash. Có sửa riêng thì dừng trước khi ghi các file quản lý khác; không có cờ force. Đưa tùy biến vào hồ sơ riêng hoặc tự hòa giải sau khi xem diff.
- `.harness/local/bindings.json` chứa đường dẫn máy và hash skill, bị gitignore. Máy khác cần bind lại. Không sao chép skill của bên thứ ba, không lưu credential.
- Khóa ngăn hai CLI ghi cùng lúc; lock sót sau crash cần kiểm tra PID trước khi xóa. Ghi atomic từng file và preflight xung đột, chưa có giao dịch rollback toàn bộ khi đĩa lỗi giữa chừng. Không dùng đồng thời editor/agent khác để sửa đúng file đang update.
- Metadata parser chỉ hỗ trợ name/description scalar và block thông dụng, không phải YAML parser đầy đủ. Catalog không thực thi skill scripts/hooks.
- Skill cấp dự án ưu tiên hơn toàn cục; trùng tên ở cùng mức cần chọn path rõ ràng. Skill user-only không được apply tự động nếu người dùng chưa gọi nó.
- Hồ sơ task portable không chứa đường dẫn skill tuyệt đối. Task/decision có thể chứa thông tin dự án do AI ghi: kiểm tra tính riêng tư trước khi commit chúng.
- `check --execute` chạy code bằng quyền terminal, không phải sandbox. Chỉ dùng lệnh một lần rồi thoát, không tương tác qua stdin. Windows dùng Job Object, POSIX dùng process group để dừng tiến trình con khi timeout hoặc lệnh cha kết thúc. POSIX không giữ được tiến trình cố ý tách session; đây không phải ranh giới bảo mật. Output đi terminal, không tự sao chép vào report JSON.
- Nơi lưu report được thử ghi trước khi chạy. Report `running` có nghĩa lượt chạy chưa ghi nhận kết quả cuối (có thể bị ngắt), không phải đã đạt. Nếu ghi kết quả cuối thất bại, CLI thông báo lệnh đã thực thi và kết quả; không chạy lại mù quáng.

## Bằng chứng và bàn giao

Sau `apply-task`, dùng `scaffold evidence` nếu cần theo dõi nghiệm thu có cấu trúc. Agent điền ngày, phiên bản nguồn, môi trường, bước chạy, kỳ vọng, thực tế và đường dẫn artifact cho từng tiêu chí. Dùng `Ran`, `Source only` hoặc `Not run`; `Ran` chỉ nói đã chạy, kết quả thật nằm ở `actual`. Không ghi credential. File do người dùng/agent sở hữu, CLI không tự xác nhận nội dung.

`scaffold game` được gọi riêng khi có nhu cầu sản xuất game; asset cần nguồn, giấy phép/credit, đường dẫn gốc, đường dẫn đóng gói và trạng thái tích hợp. Các file này không tự đi vào context; thêm vào `read_files` khi nhiệm vụ cần.

Trước bàn giao, cập nhật `.harness/handoff.md` với việc đã làm, file thay đổi, phần chưa kiểm tra và bước tiếp theo, rồi dùng `handoff` để xuất bản đọc. Lệnh không thay thế ghi chú cũ. `evidence_matches_task` chỉ đối chiếu hash hợp đồng task, không chứng minh mã nguồn hiện tại đã được kiểm tra. Khi tiêu chí đổi, giữ bằng chứng cũ và chủ động đối chiếu/bổ sung, không coi report cũ là kết quả mới.
- `doctor` không chứng minh mọi đường dẫn động, script, account hoặc plugin hoạt động. Kết nối công cụ phải kiểm tra trong runtime.

## Skill đầu vào cho các chat mới

Thư viện màu và font cá nhân, nếu có, nằm tại `.harness/local/design-library.md` của checkout chứa `harness.py`. Khi dự án cần quyết định màu, AI tự tra vài mục theo tên, sắc thái hoặc mục đích rồi kiểm tra độ phù hợp. Nếu chọn màu mới và đã kiểm tra khi áp dụng, AI bổ sung HEX, vai trò và bối cảnh vào thư viện sau khi loại trùng. Danh mục cục bộ chỉ được tra theo nhu cầu.

Thư mục `skills/project-harness/` là skill native có thể cài vào thư mục skill của agent. Để tránh phụ thuộc PATH, có thể thêm `local-install.md` bên cạnh với đường dẫn checkout và lệnh chạy local. Không đưa đường dẫn cá nhân đó lên Git. Skill này giúp discovery; AGENTS.md trong từng dự án là điểm vào bền vững khi host đọc nó. Host khác có thể cần adapter riêng; bản đầu không sửa cấu hình Claude/Gemini tự động.

Các bản sửa sau khi phát hành CLI 0.5.0: parser nhận đúng `disable-model-invocation: true` có chú thích cuối dòng. `context --reset` yêu cầu xác minh lại công cụ, đồng thời giữ bản ghi quan sát trước đó.

## Kiểm chứng

```powershell
python -m unittest discover -s tests -v
```

CI chạy các test trên Windows/Linux, Python 3.10/3.13. Có kiểm thử luồng CLI bằng subprocess, lỗi chương trình thật → sửa → chạy lại, chọn skill theo scope, context qua các phiên và bảo toàn quyết định. Bài thử trình duyệt tải ảnh/game đã được thực hiện riêng: [bằng chứng và giới hạn](docs/acceptance-2026-12-08.md). [Phân tích skill](docs/skill-selection.md) giải thích cách tránh chồng chéo. Các ca A/B cục bộ cho kết quả khác nhau theo cách thiết lập và kiểm thử; chưa có số liệu đủ để cam kết mức tiết kiệm token cho dự án khác. `route` gợi ý theo từ khóa; AI điền hợp đồng nhiệm vụ dựa trên yêu cầu thực tế và `apply-task` kiểm tra hợp đồng đó.

Xem [nguồn và kiến trúc](docs/architecture.md). Không tự động publish dự án hoặc cài phụ thuộc có phí.
