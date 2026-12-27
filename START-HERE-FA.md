# شروع از اینجا — سیستم ایجنتیک v3

این پوشه خودِ سیستم است: ارکستریتور + ۱۷ ایجنت متخصص، ۸ مرحله و ۶ دروازه انسانی.
سایت تستی در یک ریپازیتوری جدا ساخته می‌شود، نه داخل این پوشه.

## قدم ۱: دو ریپازیتوری بساز
1. در گیت‌هاب یک ریپوی خالی برای سیستم بساز، مثلاً `agentic-web-system` (بدون README).
2. یک ریپوی خالی جدا برای پروژه تستی بساز، مثلاً `campus-events` (بدون README).
3. این زیپ را در پوشه‌ای مثل `Documents\agentic-web-system` اکسترکت کن.

## قدم ۲: گیت سیستم را وصل کن (پاورشل، یکی‌یکی)
```powershell
cd "$HOME\Documents\agentic-web-system"
git init
git remote add origin https://github.com/Sajjad83Ja/agentic-web-system.git
git switch -c main
```
اسم کاربری/ریپو را با مال خودت عوض کن. اگر `gh` لاگین نیست: `gh auth login` را خودت بزن؛ توکن را در چت نفرست.

## قدم ۳: در Claude باز کن
1. پوشه `agentic-web-system` را در Claude Code/Desktop باز کن، نشست تازه بساز.
2. حالت اجازه را روی **Bypass permissions** بگذار (از منوی + پایین کادر پیام؛ اگر نبود Settings > Code > Allow bypass permissions mode).
3. اگر MCP خواست تأیید کن. فایل `.mcp.json.example` را به `.mcp.json` کپی کن تا Playwright/Context7 فعال شوند؛ Blender اختیاری است.

## قدم ۴: پرامپت کوتاه تست را بده
فقط همین را بفرست؛ سیستم خودش سؤال‌هایش را می‌پرسد، جواب‌ها را از قبل داخل پرامپت ننویس:

```text
/build-site Build a Persian RTL campus events ticket booking website in a SEPARATE target repository (I will give you its GitHub URL when you ask). Students browse events, reserve seats without double-booking, and pay with a simulated payment. Follow the full 8-stage workflow with gates G1-G6, update the dashboard at every stage, commit and push after each stage, and ask for my approval before any deploy.
```

چرا CampusEvents؟ چون دقیقاً مثال کتاب است (خرید بلیت رویداد)، هم‌خانواده سینماست ولی تازه و جدا، و همه ایجنت‌ها را درگیر می‌کند: نیازمندی، UX، معماری، فرانت، API، دیتابیس، احراز هویت، پرداخت شبیه‌سازی‌شده، تست، امنیت، دیپلوی.

## قدم ۵: دروازه‌ها را جواب بده
سیستم در G1 تا G6 می‌ایستد و از تو تأیید می‌خواهد. هر بار خلاصه/پکت دروازه را بخوان و تأیید یا اصلاح بخواه. دیپلوی فقط با تأیید صریح تو انجام می‌شود.

## اگر گیر کرد
- اگر یک مرحله بیش از ۵ دقیقه بدون فایل تازه طول کشید، Stop بزن و اسکرین‌شات بفرست.
- داشبورد پیشرفت: فایل `dashboard.html` را در مرورگر باز کن.
- بررسی سلامت سیستم: `python orchestrator/validate.py`

## ایمنی شبانه
- سیستم قبلی و سایت سینمای فعلی دست‌نخورده به‌عنوان پشتیبان می‌مانند؛ رویشان چیزی ننویس و دوباره دیپلوی نکن.
- تست شبانه فقط در ریپوی جدا انجام می‌شود. برای هر خطا حداکثر ۲ تلاش اصلاح.
- صبح اول فایل `MORNING-REPORT.md` در ریپوی تستی را بخوان: مرحله، دروازه‌ها، تست‌ها، کامیت، وضعیت دیپلوی، موانع.
- اگر خروجی شبانه خراب بود، صبح تعمیر لحظه آخری نکن؛ معماری جدید + سینمای قبلی را به‌عنوان شاهد ارائه بده.
