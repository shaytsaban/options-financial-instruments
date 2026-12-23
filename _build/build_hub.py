# Course hub. Run: python3 build_hub.py  ->  ../index.html
import os, re
H = os.path.dirname(os.path.abspath(__file__))
n = lambda s: f'<span class="n">{s}</span>'
UP = [(10, 'עקרונות בתמחור, ואופציות אירופאיות ואמריקאיות'), (11, 'גידור סיכוני ריבית ומטבע: עסקאות החלפה (Swap) לעומק'), (12, 'מנתונים כלכליים לאסטרטגיה, זירות המסחר וכשלים מפורסמים'), (13, 'סיכום לקראת המבחן')]
ups = ''.join(f'<li><span class="un">{n(i)}</span><span>{t}</span><em>בקרוב</em></li>' for i, t in UP)
src = open(os.path.join(H, '..', '..', 'finance-for-managers', 'index.html'), encoding='utf8').read()
css = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
css += '''
.lec-body .rec{padding:0;margin-top:18px}
.lec-body .rec h4{font-size:18px;margin-bottom:10px;color:var(--navy2)}
.lec-body .recbox{position:relative;aspect-ratio:16/9;width:100%;max-width:none;border-radius:16px;overflow:hidden;background:#0c1426;box-shadow:0 10px 26px rgba(22,33,58,.18);border:3px solid var(--navy2)}
.lec-body .recbox iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.lec-body .recph{position:absolute;inset:0;display:grid;place-items:center;text-align:center;color:#c9d5f2;font-size:17px;line-height:1.5;padding:20px}
.lec-body .recph b{display:block;color:#fff;font-size:24px;margin-bottom:6px}
.lec-body .recnote{margin:0 0 10px;padding:8px 12px;background:#fff7e6;border-right:4px solid #e0a100;border-radius:8px;font-size:.95em}
.lec-body .reclab{font-weight:700;color:var(--navy2);margin:12px 0 6px;font-size:.95em}.lec-body .recph b::before{content:'⏳ '}
.lec-body .rec a.yt{display:inline-block;margin-top:8px;font-weight:700;font-size:15px;color:var(--navy2);text-decoration:underline}
.contact{margin-top:14px;background:#fff7e0;border:2px solid #f0b429;border-radius:18px;padding:16px 24px;display:flex;gap:16px;align-items:center}
.contact .ic{font-size:34px;flex:none}
.ann{margin-top:14px;background:#eef9f2;border:2px solid #25a65f;border-radius:18px;padding:16px 24px;display:flex;gap:16px;align-items:flex-start}
.ann .ic{font-size:34px;flex:none}.ann .tag{display:inline-block;background:#25a65f;color:#fff;font-weight:800;font-size:14.5px;border-radius:999px;padding:2px 12px}
.ann h2{font-size:21px;font-weight:800;color:var(--navy2);margin:6px 0 4px}.ann p,.ann li{font-size:16.5px;line-height:1.5;color:#24324d}.ann ul{margin:6px 0 8px;padding-right:20px}
.ann .go2{display:inline-block;margin-top:2px;background:#1b2d55;color:#fff;font-weight:800;border-radius:10px;padding:7px 16px;text-decoration:none}
@media (max-width:760px){.ann{padding:14px 16px}.ann .ic{display:none}}
.contact h2{font-size:20px;font-weight:800;line-height:1.3;color:var(--navy2)}
.contact h2 a{direction:ltr;unicode-bidi:isolate;display:inline-block;text-decoration:underline;overflow-wrap:anywhere}
.contact p{font-size:16.5px;line-height:1.45;margin-top:3px;color:#4a4130}
@media (max-width:760px){.contact{padding:14px 16px}.contact .ic{display:none}.contact h2{font-size:18px}}
.live{margin-top:-26px;position:relative;z-index:2;background:linear-gradient(120deg,#ff6a4d,#ff8f5a);color:#fff;border-radius:20px;padding:22px 28px;display:flex;gap:20px;align-items:center;box-shadow:0 14px 34px rgba(255,106,77,.35)}
.live .ic{font-size:44px;flex:none}
.live h2{font-size:26px;font-weight:800;line-height:1.2}
.live p{font-size:16.5px;margin-top:4px;line-height:1.4}
.live p a{text-decoration:underline;font-weight:700}
.live .go{flex:none;margin-right:auto;background:#fff;color:#c4421f;font-weight:800;font-size:19px;padding:14px 26px;border-radius:14px;text-align:center;transition:transform .15s}
.live .go:hover{transform:translateY(-2px)}
.live .go small{display:block;font-weight:600;font-size:13px;color:#5d6a86}
@media (max-width:760px){.live{flex-direction:column;align-items:stretch;padding:20px 18px;margin-top:-18px}.live .ic{display:none}.live .go{margin-right:0}}
.solutions{margin-top:18px;background:#fff;border-radius:20px;padding:24px 28px;display:flex;gap:22px;align-items:flex-start;box-shadow:0 2px 0 var(--line),0 10px 30px rgba(22,33,58,.07);border-right:8px solid #6d4df2}
.solutions .ic{font-size:44px;flex:none}
.solutions h3{font-size:22px;font-weight:800;line-height:1.25}
.solutions .tag{display:inline-block;background:#ece8ff;color:#4f33c9;border-radius:99px;padding:2px 14px;font-weight:700;font-size:14px;margin-bottom:6px}
.solutions p{font-size:16px;color:var(--ink2);margin-top:6px}
.solutions .warn{margin-top:12px;background:#fff7e0;border-right:5px solid #f0b429;border-radius:10px;padding:10px 14px;font-size:15px;color:#4a4130}
.solutions .btn2{flex:none;margin-right:auto;align-self:center;background:#6d4df2;color:#fff;font-weight:800;font-size:17px;padding:12px 22px;border-radius:14px;text-align:center;transition:transform .15s}
.solutions .btn2:hover{transform:translateY(-2px)}
.solutions .btn2 small{display:block;font-weight:500;font-size:13px;opacity:.9}
.lk.x .e{background:#e3f6ea}.lk.r .e{background:#fff0d2}
.todo{margin:0 30px 26px;background:#fff7e0;border:2px solid #f0b429;border-radius:18px;padding:18px 22px}
.todo h4{font-size:18px;color:var(--navy2);margin-bottom:8px}
.todo ol{padding-inline-start:22px;font-size:16px;line-height:1.6}
.ups{list-style:none;margin-top:18px;background:var(--card);border-radius:18px;box-shadow:0 2px 0 var(--line);overflow:hidden}
.ups li{display:flex;gap:14px;align-items:center;padding:11px 22px;border-bottom:1px solid var(--line);font-size:16.5px;font-weight:600}
.ups li:last-child{border:0}
.ups .un{flex:none;width:34px;height:34px;border-radius:10px;background:#eef0f6;color:var(--navy2);display:grid;place-items:center;font-weight:800}

.todo.hw .hw-how{font-size:15.5px;line-height:1.5;margin:4px 0 8px;color:#4a4130}
.hw-t{width:100%;border-collapse:collapse;font-size:15px;background:#fff;border-radius:10px;overflow:hidden}
.hw-t th{background:#1b2d55;color:#fff;text-align:right;padding:6px 10px}
.hw-t td{padding:6px 10px;border-bottom:1px solid #eadfc6;vertical-align:top}
.hw-t td:nth-child(2){white-space:nowrap;font-weight:700;color:#a86703}
@media (max-width:760px){.hw-t{font-size:13.5px}.hw-t td,.hw-t th{padding:5px 6px}}
.lec-head h3 .draft{display:inline-block;background:#ffd37a;color:#4a2d00;font-size:.6em;font-weight:800;border-radius:8px;padding:2px 12px;vertical-align:middle;margin-inline-start:8px}
.ups em{margin-right:auto;font-style:normal;color:var(--mut);font-size:14px;font-weight:500}
@media (max-width:760px){.solutions{flex-direction:column;padding:20px 18px}.solutions .btn2{margin-right:0;width:100%}.todo{margin:0 18px 22px;padding:14px 16px}.ups li{padding:10px 14px}}
'''
page = f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>אופציות ומכשירים פיננסיים | אתר הקורס</title>
<meta name="description" content="אתר הקורס אופציות ומכשירים פיננסיים, המסלול האקדמי של המכללה למנהל, התמחות במימון: מצגות אינטראקטיביות, סיכומים, קובצי תרגול ב-Excel וסילבוס.">
<link rel="stylesheet" href="assets/fonts.css">
<style>{css}</style>
</head>
<body>
<header class="hero"><div class="wrap">
<div class="kick"><span>המסלול האקדמי של המכללה למנהל · התמחות במימון · קורס {n(123377)} · סמסטר א׳ תשפ״ז</span></div>
<h1>אופציות ומכשירים פיננסיים</h1>
<p class="lead">הקורס עוסק בחוזים עתידיים, באופציות, בעסקאות החלפה ובחוב מובנה: איך הם פועלים, כיצד מתמחרים אותם, ומתי הם מוסיפים ערך לעסק. לכל שיעור באתר: מצגת אינטראקטיבית עם פעילויות נבדקות, סיכום מורחב וקובץ תרגול ב-Excel עם קובץ פתרונות נפרד.</p>
<p class="meta">ד״ר שי צבאן · מתרגל: יהל צרפתי</p>
</div></header>
<main class="wrap">
<section class="live" id="live">
<div class="ic">🎥</div>
<div><h2>המפגשים החיים השבועיים ב-Zoom</h2><p>כל המפגשים מתקיימים בקישור הזה. ההקלטות נמצאות למטה, בכרטיס של כל שיעור: <a href="#lesson-1">למעבר להקלטות</a>.</p></div>
<a class="go" href="https://hdq-colman-ac.zoom.us/j/3160447945" target="_blank" rel="noopener">כניסה למפגש החי<small>Zoom</small></a>
</section>
<section class="contact" id="contact">
<div class="ic">✉️</div>
<div><h2>פניות לד״ר שי צבאן רק במייל: <a href="mailto:shay.tsaban@gmail.com">shay.tsaban@gmail.com</a></h2>
<p>תכתובות בכל ערוץ אחר לא ייענו. <b>חובה לרשום בכל תכתובת את שם המוסד ואת שם הקורס.</b></p></div>
</section>
<section class="ann" id="update">
<div class="ic">📣</div>
<div><span class="tag">עדכון · {n('21.12.2026')}</span><h2>מה מומלץ לתרגל השבוע</h2>
<p>במפגש 8 למדנו שתי אסטרטגיות: <b>קניית שוקת וקניית פרפר</b>, והגענו עד ההשוואה בין פרפר לכתיבת אוכף. המצגת עודכנה בהתאם, וההקלטה בכרטיס של מפגש 8.</p>
<p><b>שימו לב:</b> בשקף ההשוואה תוקנו המחירים. בכתיבת אוכף הרווח בתוך הטווח גבוה יותר מאשר בפרפר, בסכום שעולות שתי ההגנות.</p>
<ul><li><b>לתרגול:</b> שאלות המפגש (שוקת ופרפר) וקובץ התרגילים לבית ({n(4)} שאלות), כל אחד עם קובץ פתרונות.</li>
<li><b>במפגש הבא:</b> תרגול על הפרפר, ואז הגנה על מניה: Protective Put, Covered Call ו-Collar.</li></ul>
<a class="go2" href="#lesson-8">לחומרי מפגש 8</a></div>
</section>
<div class="solutions">
<div class="ic">📋</div>
<div><span class="tag">מסמך הקורס</span><h3>סילבוס הקורס</h3>
<p>{n(13)} מפגשים. <b>הציון: מבחן {n('100%')}</b>, מבחן פתוח במעבדה, על גבי מחשב. שם הקורס בידיעון: אופציות ומכשירים פיננסיים מתוחכמים.</p>
<div class="warn">מותר ומומלץ להשתמש בבינה מלאכותית בקורס. יש לבדוק את אמינות התוצרים ולאזכר אותם. פרטי המדיניות בסילבוס.</div></div>
<a class="btn2" href="materials/syllabus.pdf" target="_blank" rel="noopener">פתיחת הסילבוס<small>PDF</small></a>
</div>
<section class="block">
<h2 class="sec">השיעורים</h2>
<article class="lec" id="lesson-1">
<div class="lec-head"><div class="lec-n">1</div><div><h3>מבוא: למה צריך מכשירים מתוחכמים?</h3><div class="sub">{n('2.11.2026')} · קריאה: Hull, פרק {n(1)}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>מה זה נגזר (Derivative): שובר הטיסה, זכות ופרמיה (Premium)</li>
<li>למה נכנסים לחוזה: גידור, ספקולציה וחיסכון בעלויות</li>
<li>חשיפה (Exposure) וחשיפה נטו, עם מקרים שלמים וקרן סל מגודרת מט״ח</li>
<li>חוזה אקדמה (Forward) וחוזה עתידי (Futures)</li>
<li>סיכומים ותרגול: תרגילי אקסל קטנים ושאלות רב ברירה</li>
</ul><div class="rec" id="recording-1"><h4>🎥 הקלטת השיעור · {n('2.11.2026')}</h4><div class="recbox"><iframe src="https://www.youtube.com/embed/P6cfciT2w8Y" title="הקלטת שיעור 1" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><a class="yt" href="https://youtu.be/P6cfciT2w8Y" target="_blank" rel="noopener">לצפייה ב-YouTube</a></div></div>
<div><h4>חומרי השיעור</h4><div class="links">
<a class="lk p" href="lectures/lecture-1/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(66)} שקפים, {n(16)} תרגילי אקסל בתוך השקפים ו-{n(23)} שאלות רב ברירה, עם רמזים ופתרונות</span></span></a>
<a class="lk s" href="lectures/lecture-1/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת: הגדרות, פתרונות התרגילים ומילון מושגים</span></span></a>
<a class="lk x" href="materials/practice-1.xlsx" download><span class="e">📊</span><span><b>קובץ תרגול (Excel)</b><span class="d">{n(6)} גיליונות. ממלאים נוסחאות בתאים הצהובים</span></span></a>
<a class="lk r" href="materials/practice-1-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ פתרונות (Excel)</b><span class="d">נוסחאות חיות ותרשימים. פותחים רק אחרי שפותרים</span></span></a>
</div></div>
</div>
<div class="todo"><h4>📝 תרגול עצמי לשיעור {n(1)}</h4><ol>
<li>במצגת: חלק הסיכום והתרגול, ובסופה שלושה תרגילי בית באקסל ושש שאלות רב ברירה.</li>
<li>בקובץ התרגול ב-Excel: קודם פותרים, ורק אחר כך משווים לקובץ הפתרונות.</li>
<li>קריאה: Hull, פרק {n(1)}, החלקים על חוזה אקדמה וחוזה עתידי.</li>
</ol></div>
</article>
<article class="lec" id="lesson-2">
<div class="lec-head"><div class="lec-n">2</div><div><h3>אופציות: זכות, פרמיה וארבע פוזיציות</h3><div class="sub">{n('9.11.2026')} · קריאה: Hull, פרק {n(1)}, החלקים על אופציות</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>חזרה על מפגש 1: חוזה אקדמה, חשיפה נטו, ותרגיל חימום</li>
<li>אופציה (Option): זכות בלי חובה, תמורת פרמיה</li>
<li>ארבע פוזיציות: קונה וכותב Call, קונה וכותב Put</li>
<li>תזרים (Payoff), רווח (P&amp;L) ונקודת איזון, בטבלה, בגרף ובאקסל</li>
</ul><div class="rec" id="recording-2"><h4>🎥 הקלטת השיעור · {n('9.11.2026')}</h4><div class="reclab">חלק 1 מתוך 2</div><div class="recbox"><iframe src="https://www.youtube.com/embed/NTkaiieXm1Q" title="הקלטת שיעור 2, חלק 1" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><a class="yt" href="https://youtu.be/NTkaiieXm1Q" target="_blank" rel="noopener">לצפייה ב-YouTube</a><div class="reclab">חלק 2 מתוך 2</div><div class="recbox"><iframe src="https://www.youtube.com/embed/etjdRv-9nBg" title="הקלטת שיעור 2, חלק 2" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><a class="yt" href="https://youtu.be/etjdRv-9nBg" target="_blank" rel="noopener">לצפייה ב-YouTube</a></div></div>
<div><h4>חומרי השיעור</h4><div class="links">
<a class="lk p" href="lectures/lecture-2/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(44)} שקפים, {n(14)} תרגילי אקסל בגיליון דמוי Excel, ו-{n(3)} שאלות דיון</span></span></a>
<a class="lk s" href="lectures/lecture-2/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת: הגדרות, פתרונות התרגילים ומילון מושגים</span></span></a>
<a class="lk x" href="materials/practice-2.xlsx" download><span class="e">📊</span><span><b>קובץ תרגול (Excel)</b><span class="d">{n(3)} גיליונות. ממלאים נוסחאות בתאים הצהובים</span></span></a>
<a class="lk r" href="materials/practice-2-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ פתרונות (Excel)</b><span class="d">נוסחאות חיות ותרשימים. פותחים רק אחרי שפותרים</span></span></a>
</div></div>
</div>
</div></div>
<div class="todo hw"><h4>📝 מה פותרים עד מפגש {n(3)}: שיעורי הבית של שיעור {n(2)}</h4>
<p class="hw-how">כל התרגילים נמצאים בסוף מצגת שיעור 2, בחלק ״לבית״, ואפשר לפתור אותם בתוך השקפים: בגיליון שבשקף, עם רמז, פתרון חלקי ופתרון מלא. מתחילים ברמה 1 ומתקדמים.</p>
<table class="hw-t"><tr><th>מה</th><th>רמה</th><th>מה מתרגלים</th></tr>
<tr><td>תרגיל בית 1: Long Call באקסל</td><td>1</td><td>תזרים ורווח של קונה Call, בנוסחת MAX</td></tr>
<tr><td>תרגיל בית 2: Short Put באקסל</td><td>1</td><td>תזרים ורווח של כותב Put, כולל הסימן</td></tr>
<tr><td>תרגיל בית 3: Long Put באקסל</td><td>2</td><td>טבלה, נקודת איזון, הפסד מרבי ורווח מרבי</td></tr>
<tr><td>תרגיל בית 4: ארבע פוזיציות באקסל</td><td>3</td><td>נוסחה אחת לכל עמודה, ותרשים של ארבע הפוזיציות</td></tr>
<tr><td>תרגיל בית 5: חילוץ פרמיה באקסל</td><td>4, אתגר</td><td>מנקודת האיזון אל הפרמיה, ומחיר שנותן רווח מבוקש</td></tr>
<tr><td>שאלות דיון 1 עד 3</td><td>דיון</td><td>למה לכתוב Call, האם מיכל טעתה, Long Call מול Short Put. כותבים שלוש שורות, ורק אז פותחים את התשובה לדוגמה</td></tr>
<tr><td>שאלות רב ברירה 1 עד 6</td><td>1 עד 2</td><td>חישובי רווח, נקודת איזון, הפסד ורווח מרביים</td></tr>
<tr><td>קובץ התרגול: שלושה גיליונות</td><td>1 עד 3</td><td>Long Call עם תרשים, Put וחילוץ, ארבע פוזיציות</td></tr>
</table>
<p class="hw-how">קריאה: Hull, פרק {n(1)}, החלקים על אופציות. מה שלא הספקנו במפגש 2 (מכפיל, אירופאית ואמריקאית) עבר למפגש 3.</p>
</div>
</article>
<article class="lec" id="lesson-3">
<div class="lec-head"><div class="lec-n">3</div><div><h3>מנקודות לשקלים: מכפיל ומסך המסחר</h3><div class="sub">{n('16.11.2026')} · המשך משיעור {n(2)} · קריאה: Hull, פרקים {n(1)} ו-{n(10)}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>תזכורת ממפגש 2 בתרשימי זרימה, וחימום באקסל</li>
<li>מדד, נקודה ומכפיל (Multiplier): מנקודות לשקלים, בחוזה עתידי ובאופציה</li>
<li>אופציה אירופאית ואמריקאית: מתי ניתן לממש, וערך זמן</li>
<li>מסך המסחר של אופציות ת״א 35: ביקוש והיצע (Bid, Ask), ופקודות LMT, FOK ו-IOC</li>
<li>סימולטור מסחר: קונים, כותבים, מזיזים את המדד ורואים את הרווח וההפסד</li>
<li>דף נוסחאות מסכם של מפגשים 1 עד 3, ותרגול עצמי</li>
</ul><div class="rec" id="recording-3"><h4>🎥 הקלטת השיעור · {n('16.11.2026')}</h4><div class="recbox"><iframe src="https://www.youtube.com/embed/FMhv7-Kr_OA" title="הקלטת שיעור 3" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><a class="yt" href="https://youtu.be/FMhv7-Kr_OA" target="_blank" rel="noopener">לצפייה ב-YouTube</a></div></div>
<div><h4>חומרי השיעור</h4><div class="links">
<a class="lk p" href="lectures/lecture-3/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(33)} שקפים, {n(10)} גיליונות Excel חיים עם פתרון שלב אחר שלב, סימולטור מסחר, כתבות מהעיתונות ודף נוסחאות לחיץ</span></span></a>
<a class="lk s" href="lectures/lecture-3/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת: הגדרות, פתרונות התרגילים ומילון מושגים</span></span></a>
<a class="lk x" href="materials/practice-3.xlsx" download><span class="e">📊</span><span><b>קובץ תרגול עצמי (Excel)</b><span class="d">{n(6)} גיליונות, על כל נושאי השיעור: נקודות לשקלים, Call ו-Put על מדד, ערך זמן, ספר פקודות ומרווח</span></span></a>
<a class="lk r" href="materials/practice-3-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ פתרונות (Excel)</b><span class="d">נוסחאות חיות, תרשימים ו״מה למדנו״ בכל גיליון. פותחים רק אחרי שפותרים</span></span></a>
</div></div>
</div>
<div class="todo hw"><h4>📝 תרגול עצמי לשיעור {n(3)}</h4>
<p class="hw-how">התרגילים נמצאים בסוף מצגת שיעור 3, בחלק ״תרגול עצמי״, ואפשר לפתור אותם בתוך השקפים. לחיצה על תא בגיליון מסבירה מה הוא מייצג.</p>
<table class="hw-t"><tr><th>מה</th><th>רמה</th><th>מה מתרגלים</th></tr>
<tr><td>שלוש שאלות רב ברירה</td><td>1 עד 2</td><td>מכפיל, אופציה אירופאית, פקודת FOK</td></tr>
<tr><td>תרגול 1: Call על מדד</td><td>1</td><td>תזרים ורווח בנקודות, ורווח בשקלים</td></tr>
<tr><td>תרגול 2: Put על מדד</td><td>2</td><td>נקודת איזון, ורווח בשקלים לחמש אופציות</td></tr>
<tr><td>תרגול 3: לממש או למכור</td><td>2</td><td>ערך זמן באופציה אמריקאית</td></tr>
<tr><td>תרגול 4: פקודה בכמה רמות מחיר</td><td>3</td><td>כמה מתבצע בכל מחיר, עלות ומחיר ממוצע</td></tr>
<tr><td>סימולטור המסחר</td><td>התנסות</td><td>שמונה משימות שנבדקות אוטומטית</td></tr>
<tr><td>קובץ התרגול: שישה גיליונות</td><td>1 עד 3</td><td>כל נושאי השיעור, עם קובץ פתרונות נפרד</td></tr>
</table>
<p class="hw-how">מה שלא הספקנו במפגש 3 עבר להמשך הקורס: עסקת ההחלפה למפגש 10, וזירות המסחר, חוזה עתידי בפועל והשחקנים למפגש 12.</p>
</div>
</article>
<article class="lec" id="lesson-4">
<div class="lec-head"><div class="lec-n">4</div><div><h3>חזרה ברמת בחינה: מהנתון ועד התרשים</h3><div class="sub">{n('23.11.2026')} · שלושה סגנונות שאלה מבחינת הסיום, על החומר של מפגשים {n(1)} עד {n(3)}</div></div></div>
<div class="lec-body">
<div><h4>מה עשינו בשיעור</h4><ul class="learn">
<li>יישום בסיסי של Call ו-Put: תרחישים, טבלת רווח והפסד, תרשים, נקודת איזון וקצוות</li>
<li>חישובים וחילוצים: מהרווח אל המחיר, בנקודות ובשקלים, עם מכפיל ומספר חוזים</li>
<li>הכותב (Short): אותה שאלה מהצד השני, ותרשים של שני הקווים</li>
<li>בכל חלק: שקף עיקרים, פתרון בתוך ה-Excel קליק אחר קליק, הסעיף התיאורטי, שאלה לבד, ו״מה למדנו״</li>
</ul></div>
<div><h4>חומרי השיעור</h4><div class="links">
<a class="lk p" href="lectures/lecture-4/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(33)} שקפים, {n(16)} גיליונות Excel חיים עם פתרון שנבנה קליק אחר קליק, ״תרשימים מומלצים״ בתוך הגיליון, ו״הנפשה באקסל״ מטבלה לתרשים</span></span></a>
<a class="lk s" href="lectures/lecture-4/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">העיקרים, כל השאלות עם דרך הפתרון, והמענה לסעיפים התיאורטיים</span></span></a>
<a class="lk x" href="materials/exam-review-4.xlsx" download><span class="e">📊</span><span><b>שאלות המפגש, במבנה הבחינה (Excel)</b><span class="d">שלוש השאלות שנפתרו בכיתה: השאלה בראש הגיליון, והפתרון מתחתיה</span></span></a>
<a class="lk r" href="materials/exam-review-4-solutions.xlsx" download><span class="e">✅</span><span><b>פתרונות לשאלות המפגש (Excel)</b><span class="d">נוסחאות חיות, תרשימים, והמענה לסעיפים התיאורטיים</span></span></a>
<a class="lk x" href="materials/self-practice-4.xlsx" download><span class="e">🎯</span><span><b>קובץ תרגול עצמי (Excel)</b><span class="d">{n(9)} שאלות בסגנון הבחינה, רק על מה שנפתר במפגש. כ-{n(36)} דקות לשאלה</span></span></a>
<a class="lk r" href="materials/self-practice-4-solutions.xlsx" download><span class="e">✅</span><span><b>פתרונות לתרגול העצמי (Excel)</b><span class="d">פותחים רק אחרי שפותרים את כל השאלה</span></span></a>
</div><div class="rec" id="recording-4"><h4>🎥 הקלטת השיעור · {n('23.11.2026')}</h4><div class="recbox"><iframe src="https://www.youtube.com/embed/WZCEIEwClEE" title="הקלטת שיעור 4" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><a class="yt" href="https://youtu.be/WZCEIEwClEE" target="_blank" rel="noopener">לצפייה ב-YouTube</a></div></div>
</div>
<div class="todo hw"><h4>📝 תרגול עצמי לשיעור {n(4)}</h4>
<p class="hw-how">התרגילים נמצאים אחרי השקף האחרון של מצגת שיעור 4, בחלק ״תרגול עצמי״, ועוסקים רק במה שנפתר במפגש. פותרים בתוך השקפים: ״שלב אחר שלב״ מציג פתרון מפורט, ו״🎬 הנפשה באקסל״ מראה איך בונים את התרשים.</p>
<table class="hw-t"><tr><th>מה</th><th>סגנון</th><th>מה מתרגלים</th></tr>
<tr><td>תרגול 1: רוכשת Call</td><td>שאלה 1</td><td>תרחישים, טבלה ותרשים, נקודת איזון והפסד מרבי</td></tr>
<tr><td>תרגול 2: חילוץ ב-Put</td><td>שאלה 2</td><td>המחיר לרווח נתון, נקודת איזון ורווח מרבי</td></tr>
<tr><td>תרגול 3: Call על מדד</td><td>שאלה 2</td><td>נקודות, מכפיל ומספר אופציות, יעד רווח בשקלים</td></tr>
<tr><td>תרגול 4: הקונה והכותב</td><td>הכותב</td><td>טבלה משותפת ותרשים של שני קווים</td></tr>
<tr><td>תרגול 5: כותב Put</td><td>הכותב</td><td>תרחישים, טבלה ותרשים, רווח מרבי והפסד מרבי</td></tr>
<tr><td>תרגול 6: Put על האירו</td><td>שאלה 2</td><td>מכפיל של 10,000, רווח בשקלים, וחילוץ השער</td></tr>
<tr><td>קובץ התרגול העצמי: תשעה גיליונות</td><td>שלושת הסגנונות</td><td>השאלות האלה, ושלוש שאלות ״נסו לבד״ מהמפגש, עם קובץ פתרונות נפרד</td></tr>
</table>
<p class="hw-how">שני הסגנונות שלא הספקנו, כמה אופציות יחד ונתונים חיים, עברו למפגש 5.</p>
</div>
</article>
<article class="lec" id="lesson-5">
<div class="lec-head"><div class="lec-n">5</div><div><h3>כמה אופציות יחד: קונים, כותבים וחילוץ</h3><div class="sub">{n('30.11.2026')} · הגענו עד שקף 16, סוף חלק 1. השאר עבר למפגש 6</div></div></div>
<div class="lec-body">
<div><h4>מה עושים בשיעור</h4><ul class="learn">
<li>תזכורת קצרה: שלושת הסגנונות של מפגש 4</li>
<li>העיקרון: בכל מחיר, הרווח הכולל הוא סכום הרכיבים</li>
<li>קונים בלבד: טבלה, תרשים, שתי נקודות איזון והפסד מרבי</li>
<li>קונים וכותבים: רכיב כתוב, פרמיה נטו ותקרה לרווח</li>
<li>חילוץ על מדד: פוזיציה של שתי אופציות, בשקלים</li>
<li>הגישה מהכיתה, בשקף 9: שיפועים באקסל ריק, בהנפשה צעד אחר צעד</li>
</ul></div>
<div><h4>חומרי השיעור</h4><div class="links">
<a class="lk p" href="lectures/lecture-5/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(21)} שקפים, {n(9)} גיליונות Excel חיים עם פתרון שנבנה קליק אחר קליק</span></span></a>
<a class="lk s" href="lectures/lecture-5/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">העיקרים, השאלות עם דרך הפתרון, והמענה לסעיף התיאורטי</span></span></a>
<a class="lk x" href="materials/exam-review-5.xlsx" download><span class="e">📊</span><span><b>שאלות המפגש, במבנה הבחינה (Excel)</b><span class="d">שלוש השאלות של המפגש: השאלה בראש הגיליון, והפתרון מתחתיה</span></span></a>
<a class="lk r" href="materials/exam-review-5-solutions.xlsx" download><span class="e">✅</span><span><b>פתרונות לשאלות המפגש (Excel)</b><span class="d">נוסחאות חיות, תרשימים, והמענה לסעיפים התיאורטיים</span></span></a>
<a class="lk x" href="materials/self-practice-5.xlsx" download><span class="e">🎯</span><span><b>קובץ תרגול עצמי (Excel)</b><span class="d">{n(4)} שאלות: שתי ״נסו לבד״ מהמפגש, ושתיים לתרגול עצמי</span></span></a>
<a class="lk r" href="materials/self-practice-5-solutions.xlsx" download><span class="e">✅</span><span><b>פתרונות לתרגול העצמי (Excel)</b><span class="d">פותחים רק אחרי שפותרים את כל השאלה</span></span></a>
</div><div class="rec" id="recording-5"><h4>🎥 הקלטת השיעור · {n('30.11.2026')}</h4><div class="recbox"><iframe src="https://www.youtube.com/embed/fNSUAZZwXf4" title="הקלטת שיעור 5" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><a class="yt" href="https://youtu.be/fNSUAZZwXf4" target="_blank" rel="noopener">לצפייה ב-YouTube</a></div></div>
</div>
</article>
<article class="lec" id="lesson-6">
<div class="lec-head"><div class="lec-n">6</div><div><h3>אסטרטגיות מובנות: קניית אוכף וכתיבת אוכף</h3><div class="sub">{n('7.12.2026')} · סיכום מפגש 5, מבוא לאסטרטגיות מובנות, והאוכף משני הצדדים</div></div></div>
<div class="lec-body">
<div><h4>מה עושים בשיעור</h4><ul class="learn">
<li>סיכום מפגש 5: השילובים שבנינו בעצמנו, כל שורה עם הנוסחה שלה באקסל</li>
<li>מהשילובים אל אסטרטגיות מובנות, שלכל אחת תפקיד מוגדר: המשפך ומפת האסטרטגיות</li>
<li>רצפה, תקרה, עלות הגידור והשתתפות עצמית, כל מושג עם דוגמה</li>
<li>שלוש משפחות: מרווחים, מניה ואופציה, ותנודתיות. לכל משפחה תרשים, נוסחה לכל טור, ומסך שבונה את הגיליון מאפס</li>
<li>קניית אוכף עד הסוף, בטבלה, בתרשים ובשיקול דעת</li>
<li>כתיבת אוכף, האסטרטגיה ההפוכה: הילה וקקמייקה, טבלה מ-{n(0)} עד {n(200)}, נקודות איזון {n(85)} ו-{n(115)}, ושינוי מרבי של {n('15%')}</li>
<li>הקונה מול הכותב: אותה עסקה משני הצדדים, ותרגול: מי קונה אוכף ומי כותב</li>
</ul></div>
<div><h4>חומרי השיעור</h4><div class="links">
<a class="lk p" href="lectures/lecture-6/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(60)} שקפים, {n(9)} גיליונות Excel חיים. בכל גיליון: ״רוצים להתחיל מאקסל ריק?״</span></span></a>
<a class="lk s" href="lectures/lecture-6/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">המשפך, המשפחות עם נוסחה לכל טור, קניית אוכף וכתיבת אוכף</span></span></a>
<a class="lk x" href="materials/exam-review-6.xlsx" download><span class="e">📊</span><span><b>שאלות המפגש (Excel)</b><span class="d">שתי השאלות של המפגש, קניית אוכף וכתיבת אוכף: השאלה בראש הגיליון, והפתרון מתחתיה</span></span></a>
<a class="lk r" href="materials/exam-review-6-solutions.xlsx" download><span class="e">✅</span><span><b>פתרונות לשאלות המפגש (Excel)</b><span class="d">נוסחאות חיות, תרשימים, והמענה לסעיפים התיאורטיים</span></span></a>
<a class="lk x" href="materials/self-practice-6.xlsx" download><span class="e">🎯</span><span><b>תרגילים לבית (Excel)</b><span class="d">{n(5)} שאלות, על שני סוגי האוכף בלבד: שתי ״נסו לבד״ מהמפגש, ושלוש לתרגול עצמי</span></span></a>
<a class="lk r" href="materials/self-practice-6-solutions.xlsx" download><span class="e">✅</span><span><b>פתרונות לתרגילים לבית (Excel)</b><span class="d">פותחים רק אחרי שפותרים את כל השאלה</span></span></a>
</div></div>
<div class="rec" id="recording-6"><h4>🎥 הקלטת השיעור · {n('7.12.2026')}</h4><p class="recnote">ההקלטה עולה באיחור, ואני מתנצל על כך. ההקלטה מגיעה עד שקף {n(26)}, ואחריו פתרנו יחד באקסל את כתיבת האוכף של הילה וקקמייקה (שאלה {n(2)} בקובץ שאלות המפגש). שם הסתיים השיעור.</p><div class="recbox"><iframe src="https://www.youtube.com/embed/7dJ22xL_oqo" title="הקלטת שיעור 6" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><a class="yt" href="https://youtu.be/7dJ22xL_oqo" target="_blank" rel="noopener">לצפייה ב-YouTube</a></div></div>
</article>
<article class="lec" id="lesson-7">
<div class="lec-head"><div class="lec-n">7</div><div><h3>אסטרטגיות: מרווח עולה ומרווח יורד</h3><div class="sub">{n('14.12.2026')} · אסטרטגיה אחר אסטרטגיה, עם תרגול רב באקסל</div></div></div>
<div class="lec-body">
<div><h4>מה עושים בשיעור</h4><ul class="learn">
<li>איפה עצרנו: כתיבת אוכף של הילה וקקמייקה. סיכום מפגש 6 בחמש שורות, וחימום: שלושה מספרים מקניית אוכף וכתיבת אוכף</li>
<li>בתוך הכסף, בכסף ומחוץ לכסף: הגדרה, דוגמה, ותרגיל מיון</li>
<li>מרווח עולה (Bull Spread): קונים Call נמוך וכותבים Call גבוה. רציונל עסקי, צורה, נוסחאות, טבלה ותרשים באקסל, ומה מרוויחים לעומת Call לבד</li>
<li>מרווח יורד (Bear Spread): קונים Put גבוה וכותבים Put נמוך. ארבע נקודות בתרשים, תרגיל מיון, ושיקול דעת: מרווח יורד או Put לבד</li>
<li>שלוש שאלות לתרגול עצמי עם פתרון שלב אחר שלב</li>
</ul></div>
<div><h4>חומרי השיעור</h4><div class="links">
<a class="lk p" href="lectures/lecture-7/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(39)} שקפים, {n(9)} גיליונות Excel חיים. בכל גיליון: ״רוצים להתחיל מאקסל ריק?״</span></span></a>
<a class="lk s" href="lectures/lecture-7/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">שני המרווחים: רציונל, צורה, נוסחאות, השאלות עם דרך הפתרון, והמענה לסעיפים התיאורטיים</span></span></a>
<a class="lk x" href="materials/exam-review-7.xlsx" download><span class="e">📊</span><span><b>שאלות המפגש (Excel)</b><span class="d">שתי השאלות של המפגש, מרווח עולה ומרווח יורד: השאלה בראש הגיליון, והפתרון מתחתיה</span></span></a>
<a class="lk r" href="materials/exam-review-7-solutions.xlsx" download><span class="e">✅</span><span><b>פתרונות לשאלות המפגש (Excel)</b><span class="d">נוסחאות חיות, תרשימים, והמענה לסעיפים התיאורטיים</span></span></a>
<a class="lk x" href="materials/self-practice-7.xlsx" download><span class="e">🎯</span><span><b>תרגילים לבית (Excel)</b><span class="d">{n(5)} שאלות, על שני המרווחים בלבד: שתי ״נסו לבד״ מהמפגש, ושלוש לתרגול עצמי</span></span></a>
<a class="lk r" href="materials/self-practice-7-solutions.xlsx" download><span class="e">✅</span><span><b>פתרונות לתרגילים לבית (Excel)</b><span class="d">פותחים רק אחרי שפותרים את כל השאלה</span></span></a>
</div></div>
<div class="rec" id="recording-7"><h4>🎥 הקלטת השיעור · {n('14.12.2026')}</h4><div class="reclab">חלק 1 מתוך 2</div><div class="recbox"><iframe src="https://www.youtube.com/embed/Bp8fBtCZN0U" title="הקלטת שיעור 7, חלק 1" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><a class="yt" href="https://youtu.be/Bp8fBtCZN0U" target="_blank" rel="noopener">לצפייה ב-YouTube</a><div class="reclab">חלק 2 מתוך 2</div><div class="recbox"><iframe src="https://www.youtube.com/embed/kcVV4Jrxg3c" title="הקלטת שיעור 7, חלק 2" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><a class="yt" href="https://youtu.be/kcVV4Jrxg3c" target="_blank" rel="noopener">לצפייה ב-YouTube</a></div></div>
</article>
<article class="lec" id="lesson-8">
<div class="lec-head"><div class="lec-n">8</div><div><h3>אסטרטגיות: שוקת ופרפר</h3><div class="sub">{n('21.12.2026')} · קניית שוקת וקניית פרפר, עם תרגול באקסל</div></div></div>
<div class="lec-body">
<div><h4>מה עושים בשיעור</h4><ul class="learn">
<li>איפה עצרנו: מרווח יורד או Put לבד. סיכום מפגש 7 וחימום</li>
<li>קניית שוקת (Long Strangle): למה לא אוכף, טבלה ותרשים באקסל, איור ביד ושוקת מול אוכף</li>
<li>קניית פרפר (Long Butterfly): קונים שני קצוות וכותבים פעמיים את המרכז. טבלה ותרשים באקסל ואיור ביד</li>
<li>פרפר מול כתיבת אוכף: מה משלמים על ההגנה, ובדיקת שפיות למחירים בשוק</li>
<li>תרגול עצמי: שוקת ופרפר, עם פתרון שלב אחר שלב</li>
</ul></div>
<div><h4>חומרי השיעור</h4><div class="links">
<a class="lk p" href="lectures/lecture-8/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(37)} שקפים, {n(6)} גיליונות Excel חיים. בכל גיליון: ״רוצים להתחיל מאקסל ריק?״</span></span></a>
<a class="lk s" href="lectures/lecture-8/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">שוקת ופרפר: רציונל, צורה, נוסחאות, השאלות עם דרך הפתרון והמענה לסעיפים התיאורטיים</span></span></a>
<a class="lk x" href="materials/exam-review-8.xlsx" download><span class="e">📊</span><span><b>שאלות המפגש (Excel)</b><span class="d">שתי השאלות של המפגש: קניית שוקת וקניית פרפר, כל אחת בגיליון משלה</span></span></a>
<a class="lk r" href="materials/exam-review-8-solutions.xlsx" download><span class="e">✅</span><span><b>פתרונות לשאלות המפגש (Excel)</b><span class="d">נוסחאות חיות, תרשימים, והמענה לסעיפים התיאורטיים</span></span></a>
<a class="lk x" href="materials/self-practice-8.xlsx" download><span class="e">🎯</span><span><b>תרגילים לבית (Excel)</b><span class="d">{n(4)} שאלות: שתי ״נסו לבד״ ושתיים לתרגול עצמי</span></span></a>
<a class="lk r" href="materials/self-practice-8-solutions.xlsx" download><span class="e">✅</span><span><b>פתרונות לתרגילים לבית (Excel)</b><span class="d">פותחים רק אחרי שפותרים את כל השאלה</span></span></a>
</div></div>
<div class="rec" id="recording-8"><h4>🎥 הקלטת השיעור · {n('21.12.2026')}</h4><div class="recbox"><iframe src="https://www.youtube.com/embed/VRKm8P8nXtQ" title="הקלטת שיעור 8" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><a class="yt" href="https://youtu.be/VRKm8P8nXtQ" target="_blank" rel="noopener">לצפייה ב-YouTube</a></div>
</div>
</article>
<article class="lec" id="lesson-9">
<div class="lec-head"><div class="lec-n">9</div><div><h3>אסטרטגיות: הגנה על מניה <span class="draft">טיוטה</span></h3><div class="sub">{n('28.12.2026')} · פרפר מול כתיבת אוכף, מניה עם אופציה, וסולם של שישה תרגילים</div></div></div>
<div class="lec-body">
<div><h4>מה עושים בשיעור</h4><ul class="learn">
<li>איפה עצרנו: פרפר מול כתיבת אוכף, במעבדה שמזיזים בה את המחיר. חימום על שוקת ופרפר</li>
<li>פרפר: איזו אסטרטגיה מתאימה למי, מאיזה מחיר הפרפר עדיף, ומענה לסעיף תיאורטי</li>
<li>מניה ואופציה: Protective Put (רצפה), Covered Call (תקרה) ו-Collar (שתיהן), כל אחת בנפרד: ציור ביד, מעבדה, נוסחאות ותרגיל באקסל</li>
<li>סולם של {n(6)} תרגילים, מהקל אל הכבד: ממניה אחת ועד החלטה של ועדת השקעות</li>
<li>טבלת סיכום של שבע האסטרטגיות, ותרגול עצמי</li>
</ul></div>
<div><h4>חומרי השיעור</h4><div class="links">
<a class="lk p" href="lectures/lecture-9/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(52)} שקפים, {n(13)} גיליונות Excel חיים. בכל גיליון: ״רוצים להתחיל מאקסל ריק?״</span></span></a>
<a class="lk s" href="lectures/lecture-9/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">הגנה על מניה: נוסחאות, השאלות עם דרך הפתרון והמענה לסעיפים התיאורטיים</span></span></a>
<a class="lk x" href="materials/exam-review-9.xlsx" download><span class="e">📊</span><span><b>שאלות המפגש (Excel)</b><span class="d">{n(4)} שאלות המפגש, ואחריהן {n(6)} מדרגות הסולם מהקל אל הכבד. כל אחת בגיליון משלה</span></span></a>
<a class="lk r" href="materials/exam-review-9-solutions.xlsx" download><span class="e">✅</span><span><b>פתרונות לשאלות המפגש (Excel)</b><span class="d">נוסחאות חיות, תרשימים, והמענה לסעיפים התיאורטיים</span></span></a>
<a class="lk x" href="materials/self-practice-9.xlsx" download><span class="e">🎯</span><span><b>תרגילים לבית (Excel)</b><span class="d">{n(3)} שאלות לתרגול עצמי: קל, בינוני ומאתגר</span></span></a>
<a class="lk r" href="materials/self-practice-9-solutions.xlsx" download><span class="e">✅</span><span><b>פתרונות לתרגילים לבית (Excel)</b><span class="d">פותחים רק אחרי שפותרים את כל השאלה</span></span></a>
</div></div>
</div>
</article>
<h2 class="sec" style="margin-top:36px">השיעורים הבאים</h2>
<ul class="ups">{ups}</ul>
</section>
<footer>ד״ר שי צבאן · פניות רק במייל: <a href="mailto:shay.tsaban@gmail.com">shay.tsaban@gmail.com</a>, עם שם המוסד ושם הקורס</footer>
</main>
</body>
</html>
'''
assert '—' not in page and '־' not in page
open(os.path.join(H, '..', 'index.html'), 'w', encoding='utf8').write(page)
print('hub', len(page))
