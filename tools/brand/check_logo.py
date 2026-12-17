"""فحص ثبات الشعار في كل الصفحات (approvals/sites-logo-consistency-20261218).
شغّله بعد أي تعديل على src/home أو src/ds.py:  python3 tools/brand/check_logo.py
القياس المعتمد (lockup v2): سطح المكتب رمز 24.8 + فراغ 11.4 + كلمة 140 (= 176.2)، الجوال 20.9 + 9.6 + 118 (= 148.5)،
التذييل 26.6 + 12.2 + 150 (= 188.8). لا يُستخدم الرمز الملوّن e-color إلا في خاتمة القابضة."""
import glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
for f in sorted(glob.glob(os.path.join(ROOT, 'src', 'home', '**', 'index.html'), recursive=True)):
    s = open(f, encoding='utf-8').read(); r = os.path.relpath(f, ROOT)
    if 'l-mono-w.svg' in s:  # القابضة: صورة الـlockup الجاهزة
        for need in ('header .in>a:first-child{flex:none}', 'header .logo.lk{width:176.2px}', 'header .logo.lk{width:148.5px}', 'footer .flk{display:block;width:188.8px'):
            if need not in s: bad.append(f'{r}: missing {need}')
        if re.search(r'class="flk"[^>]*style="[^"]*width:', s): bad.append(f'{r}: inline width on footer lockup')
    else:  # القطاعات: رمز + كلمة + وصف
        for need in ('.brand img{width:140px', '.brand .em{width:24.8px;height:24.8px', 'gap:11.4px', '.brand img{width:118px}',
                     'header .brand .em{width:20.9px;height:20.9px', 'footer .brand img{width:150px}', 'footer .brand .em{width:26.6px;height:26.6px'):
            if need not in s: bad.append(f'{r}: missing {need}')
    if '<header' in s:
        hdr = s[s.index('<header'):s.index('</header>')]
        if 'e-color' in hdr: bad.append(f'{r}: full-colour emblem in header')
ds = open(os.path.join(ROOT, 'src', 'ds.py'), encoding='utf-8').read()
if 'class="bn"' in ds: bad.append('src/ds.py: side label (.bn) back next to the lockup')
for need in ('.lk .em{width:24.8px;height:24.8px', 'width:140px', '.hdr .lk .em{width:20.9px;height:20.9px', '.ftr .fl .lk svg{width:150px}'):
    if need not in ds: bad.append(f'src/ds.py: missing {need}')
print('\n'.join(bad) or 'logo OK on all pages'); sys.exit(1 if bad else 0)
