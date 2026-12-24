# نظام ياسين · Yasin OS

نظام تشغيل بواجهة رسومية، مكتوب كله بـ[لغة ياسين](https://github.com/Azzam-Alrashed/Yasin)، ويُبرمج مباشرة على تيك توك خطوة خطوة.

An operating system simulation with a graphical desktop, written entirely in [Yasin](https://github.com/Azzam-Alrashed/Yasin), an Arabic programming language. It runs as a normal program and plays by itself; it does not boot a real computer.

## كيف يعمل · How it works

The OS prints drawing orders in Arabic, one after another, and a screen paints them: `مربع ٤٠ ١٠٠ ٥٠٠ ٥٠ أزرق` is a rectangle, `نص …` is text, `صوت نقرة` is a click, `|` ends a picture. The screen used on the stream belongs to [azzam-stream](https://github.com/Azzam-Alrashed/azzam-stream) (not published there yet), so in a terminal you see the orders as text.

| الملف | العمل |
|---|---|
| `شاشة.يس` | أوامر الرسم: لوّن، دوّر، انقش، وسّط · drawing orders |
| `إقلاع.يس` | فحص الجهاز والشعار · hardware check and logo |
| `شعار.يس` | الجمل بحمله، رمز الثبات · the laden camel, for endurance |
| `أوامر.يس` | سطر الأوامر: يفهم الأمر ويرد · command line |
| `ملفات.يس` | مدير الملفات: قراءة وحذف وإنشاء وحفظ · files |
| `معالج.يس` | المعالج: يوزع الأدوار على البرامج · round-robin scheduler |
| `نوافذ.يس` | رسم النوافذ · windows |
| `مكتب.يس` | سطح المكتب والأيقونات والفأرة وقائمة ابدأ · desktop, icons, mouse, start menu |
| `برامج.يس` | المفكرة والحاسبة والساعة والرسام · notepad, calculator, clock, paint |
| `دووم.يس` | لعبة دووم داخل نافذة، وكل معركة مختلفة · Doom in a window |
| `حساب.يس` | الدخول بالرقم السري والإعدادات والإطفاء · login, settings, shutdown |
| `ثعبان.يس` | لعبة الثعبان: يحسب أقرب طريق ويلعب لحاله · a snake that plays by itself |
| `لعب.يس` | يفتح الثعبان من سطح المكتب · starts the snake |
| `واجهة.يس` | مكتبة الواجهات: تقول وش تبي، وهي تحسب المكان · UI kit with automatic layout |
| `تجربة.يس` | شاشتين مبنية بالمكتبة · two screens made with it |
| `نظام.يس` | يبدأ كل شي · starts everything |

## التشغيل · Run

```bash
yasin شغّل نظام.يس
yasin شغّل لعب.يس
```

You need the [Yasin compiler](https://github.com/Azzam-Alrashed/Yasin). A run saves `فكرة.txt`, `خلفية.txt`, `معارك.txt` and `ثعابين.txt` in the current folder.

### واجهة · UI kit

Say what is on the screen; the kit works out every place and size.

```
لتكنِ الأزرارُ قائمةً فيها: كبسةُ «دخول»، كبسةُ «إلغاء».
لتكنِ البوابةُ قائمةً فيها: لافتةُ «أهلًا وسهلًا»، مدخلةُ «الاسم»، صفيفُ الأزرارِ.
شيّدْ «الدخول» والبوابةَ.
```

`لافتة` title · `فقرة` text · `مدخلة` input · `كبسة` button · `رمزية` round badge with a letter · `عينة` colour to choose · `بشارة` good news · `تنبيهية` warning · `صفيف` a row of one to four elements

Check it with `mise run check`.
