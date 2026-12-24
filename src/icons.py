# أيقونات SVG رفيعة (hairline) بدل الأسهم والرموز النصية — قاعدة سلطان 24/12/2026:
# «لا رموز إيموجي أو أسهم نصية تتحول لإيموجي في أي موقع لنا — أيقونات SVG رفيعة فقط».
# الرموز مثل (الأسهم وعلامة الصح وعلامة الحقوق) تُعرض على iPhone كإيموجي ملوّن؛ لا تُكتب نصًا في أي صفحة. الفحص: tools/no_emoji_check.py
# اللون currentColor (أبيض/أسود/درجات الأسود حسب سياقها)، سماكة الخط 1.25px ثابتة، بحجم النص، aria-hidden.
from urllib.parse import quote

_ST = 'fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"'
PATHS = {
    'ne': '<path d="M4.5 11.5 11.5 4.5M5.5 4.5h6v6"/>',       # خارجي/انتقال (LTR)
    'nw': '<path d="M11.5 11.5 4.5 4.5M10.5 4.5h-6v6"/>',     # مرآته في RTL
    'e': '<path d="M2.5 8h11M9.5 4l4 4-4 4"/>',               # التالي في LTR
    'w': '<path d="M13.5 8h-11M6.5 4l-4 4 4 4"/>',            # التالي في RTL
    'check': '<path d="M3 8.5 6.5 12 13 4.5"/>',
    'copy': '<circle cx="8" cy="8" r="6.25"/><path d="M10.1 6.1a2.75 2.75 0 1 0 0 3.8"/>',
}
_STYLE = 'display:inline-block;width:.82em;height:.82em;vertical-align:-.06em;overflow:visible;flex:none'


def svg(name, label=None, cls='ic'):
    a11y = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return (f'<svg class="{cls} ic-{name}" viewBox="0 0 16 16" {a11y} focusable="false" style="{_STYLE}">'
            f'<g {_ST}>{PATHS[name]}</g></svg>')


def ext(lang):
    """سهم «انتقال/رابط خارجي»: شمال-شرق في الإنجليزية، ومرآته في العربية."""
    return svg('nw' if lang == 'ar' else 'ne')


def fwd(lang):
    """سهم «التالي»: يمين في الإنجليزية، يسار في العربية."""
    return svg('w' if lang == 'ar' else 'e')


def copyright(lang):
    return svg('copy', 'حقوق النشر' if lang == 'ar' else 'Copyright')


def mask_css(name, sw=1.4):
    """قيمة mask لعناصر ::after (CSS لا يقبل currentColor داخل content:url)."""
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><g fill="none" stroke="#000" stroke-width="{sw}" '
         f'stroke-linecap="round" stroke-linejoin="round">{PATHS[name]}</g></svg>')
    u = 'url("data:image/svg+xml,' + quote(s, safe='') + '")'
    return f'-webkit-mask:{u} center/contain no-repeat;mask:{u} center/contain no-repeat'


def after_arrow(lang):
    """بديل السهم النصي في content داخل ::after — سهم رفيع بلون النص."""
    return ('content:"";display:inline-block;width:.8em;height:.8em;margin-inline-start:.4em;vertical-align:-.05em;'
            'background:currentColor;' + mask_css('w' if lang == 'ar' else 'e'))
