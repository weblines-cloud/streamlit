# Streamlit starter

[![Deploy on Weblines](https://img.shields.io/badge/Deploy%20on-Weblines-25e07a?style=for-the-badge)](https://console.weblines.ir/deploy?repo=https://github.com/weblines-cloud/streamlit)

A minimal Streamlit data app (chart, inputs, CSV upload), ready to deploy on [Weblines Cloud](https://weblines.ir).

- Listens on `0.0.0.0` and the `PORT` env var (default `3000`), which is what Weblines expects.
- Health check path: `/_stcore/health` (answers `ok`). Streamlit has no `/health`.
- Builds from the `Dockerfile` in this repo; runs as a non-root user.
- Settings in `.streamlit/config.toml`: headless, no usage stats, no file watcher, 50 MB upload limit.
- `GREETING` is read at start: change it in the console and restart.
- Streamlit talks to the browser over a WebSocket (`/_stcore/stream`); the platform proxy passes it through.

## Deploy

Click **Deploy on Weblines** above, or in the console: **New service → Custom app → Git repo**, paste `https://github.com/weblines-cloud/streamlit`, keep port `3000`.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

<div dir="rtl">

## قالبِ Streamlit

قالبِ آماده‌ی یک اپِ داده‌ی Streamlit (نمودار، ورودی و آپلودِ CSV) برای دیپلوی روی [ابر وب‌لاینز](https://weblines.ir).

- روی `0.0.0.0` و پورتِ متغیرِ `PORT` گوش می‌دهد (پیش‌فرض `3000`)؛ همان چیزی که وب‌لاینز انتظار دارد.
- مسیرِ بررسیِ سلامت `/_stcore/health` است (جوابِ `ok`). Streamlit مسیرِ `/health` ندارد.
- با `Dockerfile` ِ همین ریپو build می‌شود و با کاربرِ غیر root اجرا می‌شود.
- تنظیمات در `.streamlit/config.toml`: حالتِ headless، بدونِ ارسالِ آمار، بدونِ پاییدنِ فایل‌ها، سقفِ آپلودِ ۵۰ مگابایت.
- `GREETING` موقعِ شروع خوانده می‌شود: در کنسول عوضش کنید و Restart کنید.
- Streamlit با مرورگر از راهِ WebSocket (`/_stcore/stream`) حرف می‌زند و پروکسیِ پلتفرم آن را عبور می‌دهد.

### دیپلوی

روی دکمه‌ی **Deploy on Weblines** بزنید، یا در کنسول: **سرویس جدید ← اپلیکیشن ← گیت**، آدرسِ `https://github.com/weblines-cloud/streamlit` را بدهید و پورت را `3000` بگذارید.

</div>
