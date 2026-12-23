# Evaluator

## Công cụ duyệt video

Cần Python 3.11+, `pip install -r ../requirements.txt` và biến môi trường `OPENROUTER_API_KEY`.

```
python tool.py
```

Trình duyệt mở `http://127.0.0.1:8765`: chọn video MP4, dán brief, chọn gói rồi chốt từng lỗi. Mỗi lần chấm bị chặn ở $0,5. Video và brief được gửi tới OpenRouter.

## Chạy bằng Opus

Cần thêm [Claude Code CLI](https://code.claude.com/docs) đã đăng nhập.

```
python evaluate.py run <tên> <video> <brief.json> [nền tảng]
```

Ví dụ:

```
python evaluate.py run gsm film.mp4 briefs/gsm_doc.json instagram_reels
```

Thử luật chấm, không cần cài gì thêm: `python test_evaluate.py`

## Nối với agent

```
python agent_loop.py examples/result.json
python agent_loop.py examples/result.json --trace examples/trace.json --human examples/human.json
```

Lệnh đầu trả `ask_human`, lệnh sau trả `fix` kèm đúng shot cần sửa. `result.json` là kết quả thật của gói Tiêu chuẩn trên video Green SM dọc; `trace.json` và `human.json` là dữ liệu minh họa.

## File

Kết quả nằm trong `runs/<tên>/`: `phieu.md` cho người xem lại, `result.json` cho máy đọc.

| File | Việc |
|---|---|
| `measure.py` | Đo thời lượng, aspect ratio, âm lượng, đứng hình, nhấp nháy |
| `evaluate.py` | Gọi AI chấm, lọc phát hiện, áp luật, ra kết luận |
| `api_judge.py` | Chấm qua Claude API, có trần chi tiêu mỗi video |
| `tool.py`, `tool.html` | Công cụ duyệt video |
| `compare.py` | So lỗi giữa hai bản render cùng brief |
| `agent_loop.py`, `test_agent_loop.py` | Trả việc tiếp theo cho agent dạng JSON, và kiểm thử |
| `openrouter_judge.py` | Gửi thẳng video cho Gemini, Qwen qua OpenRouter, có trần chi tiêu |
| `zoom.py` | Công cụ phóng to frame cho AI |
| `error_codes.py`, `error_report.py` | Mã lỗi và báo cáo phiếu lỗi |
| `test_evaluate.py` | Kiểm thử luật |
