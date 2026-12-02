# flezi-e3-tenant-support

Trợ lý hỗ trợ người thuê căn hộ (Tenant Support Assistant), dự án cá nhân để học Flezi-E3 Level 2.
Cấu trúc theo sample NovaMart của tuần 1, bổ sung RAG, ticket schema, verification và RAGAS theo
yêu cầu của domain **#20 Real estate / Tenant Support**.

**Mục tiêu tuần 1:** trả lời câu hỏi về hợp đồng, phí, nội quy kèm trích dẫn điều khoản; tạo ticket
sửa chữa dạng JSON có `intent` và `urgency`; có LangSmith trace từng bước và báo cáo RAGAS baseline.

> Dữ liệu trong `data/raw/` là tài liệu **giả định** (tòa nhà Riverside Residences không có thật).

## Cách chạy

Các lệnh dưới đây dành cho **Git Bash trên Windows**. Cần Python 3.12 hoặc 3.13 (`python --version`).

### Cài đặt (làm một lần)

```bash
cd flezi-e3-tenant-support
cp .env.example .env               # rồi mở .env, chọn A hoặc B (xem "Cấu hình .env")

python -m venv .venv
source .venv/Scripts/activate      # đầu dòng lệnh sẽ hiện (.venv)
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Cấu hình `.env`

Project dùng được với **bất kỳ API tương thích OpenAI** nào. `.env.example` có sẵn hai lựa chọn; giữ một, xóa cái còn lại.

| Biến | A: API key OpenAI riêng | B: Portal của khóa học |
| --- | --- | --- |
| `OPENAI_API_KEY` | Key của bạn (`sk-...`) | Key do khóa học cấp |
| `OPENAI_BASE_URL` | `https://api.openai.com/v1` | `https://aiportalapi.stu-platform.live/jpe` |
| `OPENAI_MODEL` | Một model nhỏ, rẻ, ví dụ `gpt-4o-mini` | Model của portal, ví dụ `DeepSeek-V4-Flash` |
| `EMBEDDING_MODEL` | `text-embedding-3-small` | Hỏi giáo viên tên embedding model |

- **`OPENAI_MODEL` phải có thật ở nhà cung cấp đã chọn.** Dùng tên model của portal với key OpenAI sẽ báo lỗi `404`, và ngược lại.
- **Luôn ghi rõ `OPENAI_BASE_URL`.** Giá trị mặc định trong `src/config.py` là URL của portal.
- **Không sửa `src/config.py` để điền cấu hình riêng.** Mọi giá trị riêng của máy bạn chỉ nằm trong `.env`.
- Kiểm tra settings đã đọc đúng chưa (không in key ra màn hình):

```bash
python -c "from src.config import get_settings; s = get_settings(); print(s.openai_model, s.openai_base_url, bool(s.openai_api_key))"
```

**Nếu dùng API key OpenAI riêng (lựa chọn A):**

- Đặt **hạn mức chi tiêu** trong trang Billing / Limits của tài khoản OpenAI, ví dụ 5–10 USD/tháng.
- RAGAS (Task 9) gọi LLM rất nhiều lần: chạy thử 3 câu, xem trang Usage, rồi mới chạy đủ bộ test.
- Trước mỗi commit, chạy `git status` và chắc chắn **không có `.env`**. Nếu lỡ đưa key lên GitHub, thu hồi key ngay trên trang OpenAI rồi tạo key mới; xóa commit thôi là không đủ.

### Mỗi lần mở terminal mới

```bash
cd flezi-e3-tenant-support
source .venv/Scripts/activate
```

### Lệnh thường dùng (sau khi đã activate)

```bash
python -m src.ingestion.build_index   # Pipeline A: tạo vector index (sau khi làm TODO)
python app.py                          # mở http://localhost:7860, dừng bằng Ctrl+C
python -m pytest tests/ -q             # test offline, không gọi LLM
python -m eval.run_ragas               # RAGAS baseline (sau khi làm TODO)
deactivate                             # thoát venv
```

### Lỗi thường gặp trên Windows

| Lỗi | Cách sửa |
| --- | --- |
| `Python was not found; run without arguments to install from the Microsoft Store` | Dùng `python` hoặc `py`, không dùng `python3`. Có thể tắt hẳn shortcut ở Settings → Apps → Advanced app settings → App execution aliases (tắt `python.exe`, `python3.exe`) |
| `.venv/bin/pip: No such file or directory` | Trên Windows venv nằm ở `.venv/Scripts/`, không phải `.venv/bin/` |
| `pip install` lỗi khi build `chromadb` hoặc `ragas` | Cài Python 3.12 rồi tạo lại venv: `rm -rf .venv && py -3.12 -m venv .venv` |
| Tiếng Việt trong log bị lỗi font | Chạy `export PYTHONUTF8=1` trước khi chạy app |

<details>
<summary>macOS / Linux</summary>

```bash
cp .env.example .env
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest tests/ -q
```

</details>

### Docker (tùy chọn)

```bash
docker build -t tenant-support .
docker run --rm -p 7860:7860 --env-file .env tenant-support
```

## Luồng xử lý (LangGraph)

```text
START → intake → ┬─ knowledge ─┐
                 ├─ ticketing ─┼→ compose → verify → END
                 └─────────────┘   (câu hỏi ngoài phạm vi đi thẳng tới compose)
```

- **intake:** structured output → `IntakeResult(intents, urgency, issue_summary, ticket_id)`
- **route:** code Python (không dùng LLM) chọn node tiếp theo; câu hỏi gồm cả hai loại thì chạy song song
- **knowledge:** RAG trên tài liệu, trả lời kèm citation `(file, section)`
- **ticketing:** tạo ticket hoặc tra trạng thái; không tìm thấy thì `NOT_FOUND`, không bịa
- **compose:** gộp kết quả thành bản nháp `Answer`
- **verify:** kiểm tra bằng code; không đạt thì trả safe error

## Cấu trúc thư mục

```text
app.py                          # entry point (uvicorn)
Dockerfile, .dockerignore       # container (non-root, HEALTHCHECK /health)
data/
  raw/                          # tài liệu nguồn: lease_contract, building_rules, fees, faq
  tickets.json                  # kho ticket giả lập
  manifest.csv                  # ingestion manifest (do build_index ghi)
  index/                        # vector index (tạo ra khi chạy, không commit)
eval/
  testset.jsonl                 # bộ câu hỏi + ground truth (mục tiêu 30 câu)
  run_ragas.py                  # chấm faithfulness, context precision
  reports/                      # báo cáo baseline
docs/decisions.md               # ghi chép quyết định thiết kế
src/
  paths.py, config.py           # đường dẫn, đọc .env
  constants.py                  # tên node, quy tắc SLA, câu hỏi demo
  llm.py, logging.py
  schemas/                      # hợp đồng dữ liệu (Pydantic): intake, ticket, answer
  ingestion/                    # Pipeline A: loaders → chunker → build_index
  retrieval/retriever.py        # Pipeline B: tìm trong index đã có
  agents/
    shared/build.py             # build_agent() = create_agent + ToolRetryMiddleware
    knowledge_agent/            # agent.py · prompts.py · tools.py (search_policy)
    ticketing_agent/            # agent.py · prompts.py · tools.py · store.py
  orchestrator/
    state.py                    # TenantState: các key mà từng node sở hữu
    intake.py                   # classify_intake (structured output)
    routing.py                  # route_after_intake (code Python)
    graph.py                    # StateGraph và các node
  verification/checks.py        # verify_answer, safe_error
  observability/tracing.py      # run_config cho LangSmith (request_id, tags)
  apis/                         # FastAPI: /health, /api/chat (SSE), /api/chat/reset, /api/demo-questions
web/                            # giao diện chat tối giản
tests/                          # test offline; test_todo_week1.py là đặc tả cho các TODO
```

## Ánh xạ với 5 layer của harness

| Layer | Thư mục |
| --- | --- |
| Orchestration | `orchestrator/` (graph, intake, routing) |
| Context | `ingestion/`, `retrieval/`, prompts |
| Tools | `agents/*/tools.py`, `agents/ticketing_agent/store.py` |
| Verification | `schemas/`, `verification/` |
| Operations | `observability/`, `logging.py`, `eval/` |

## Phần đã có và phần cần tự làm

**Đã có (chạy được):** config, API + SSE, web UI, Docker, schemas, routing, ticket store, SLA, khung graph, test.

**Cần tự làm:** tìm `TODO(week-1)` trong code. Thứ tự gợi ý:

- [ ] `ingestion/chunker.py` · `chunk_document`: chia theo heading, gắn `file` và `section`
- [ ] `retrieval/retriever.py` · `get_embeddings`, `search`
- [ ] `ingestion/build_index.py` · `build_index`: ghi Chroma và manifest
- [ ] `agents/ticketing_agent/tools.py` · `create_repair_ticket`, `get_ticket_status`
- [ ] `orchestrator/intake.py` · `classify_intake`: structured output + fallback
- [ ] `orchestrator/graph.py` · `knowledge_node`, `ticketing_node`
- [ ] `verification/checks.py` · `verify_answer`: 4 quy tắc
- [ ] `eval/testset.jsonl`: mở rộng lên 30 câu (có câu không có đáp án, câu khẩn cấp, câu hỏi ghép)
- [ ] `eval/run_ragas.py`: báo cáo baseline
- [ ] Bật LangSmith trong `.env`, chụp trace từng node

Mỗi khi xong một TODO, bỏ `@TODO` ở test tương ứng trong `tests/test_todo_week1.py` và cho nó pass.

## Cần kiểm tra

- Portal có cung cấp **embedding model** không. Nếu không, dùng embedding local cho Chroma.
- API của **RAGAS** khác nhau giữa các phiên bản; xem tài liệu đúng phiên bản đã cài.
