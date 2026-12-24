# نظام ياسين · Yasin OS

نظام تشغيل بواجهة رسومية، مكتوب كله بـ[لغة ياسين](https://github.com/Azzam-Alrashed/Yasin)، ويُبرمج مباشرة على تيك توك خطوة خطوة.

An operating system simulation with a graphical desktop, written entirely in [Yasin](https://github.com/Azzam-Alrashed/Yasin), an Arabic programming language. It runs as a normal program and plays by itself; it does not boot a real computer.

## كيف يعمل · How it works

The OS prints drawing orders in Arabic, one after another, and a screen paints them: `مربع ٤٠ ١٠٠ ٥٠٠ ٥٠ أزرق` is a rectangle, `نص …` is text, `صوت نقرة` is a click, `|` ends a picture. The screen used on the stream is `retro/js/graphics.js` in [azzam-stream](https://github.com/Azzam-Alrashed/azzam-stream).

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
| `نظام.يس` | يبدأ كل شي · starts everything |

## التشغيل · Run

```bash
yasin شغّل نظام.يس
```

Check it with `mise run check`.
