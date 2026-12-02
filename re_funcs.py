"""
APL - Regular Expression Library Functions
Transpiles Arabic regex keywords to Python re module calls
"""
import re

RE_FUNCS = {
    "تحقق_نمط": "_apl_re.test",
    "استخرج_أول": "_apl_re.first",
    # بحث (Searching)
    "بحث_نمطي": "re.search",
    "بحث_شامل": "re.findall",
    "بحث_مكرر": "re.finditer",
    
    # استبدال (Substitution)
    "استبدل": "re.sub",
    "استبدل_عدد": "re.subn",
    
    # تقسيم (Splitting)
    "قسم_نمطي": "re.split",
    
    # تجميع (Groups)
    "مجموعة_نمطية": "_apl_re.group",
    "مجموعات_نمطية": "_apl_re.groups",
    
    # مطابقة (Matching)
    "مطابقة": "re.fullmatch",
    
    # تجميع النمط (Pattern compilation)
    "جمع_نمط": "re.compile",
    
    # هروب (Escaping)
    "هرب": "re.escape",
    "بحث_كامل": "re.fullmatch",
}

RE_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(RE_FUNCS.keys(), key=len, reverse=True)) + r")\s*\("

# Help text for CLI
RE_HELP = [
    "# بحث (Searching)",
    "بحث_نمطي(نمط, نص)     - بحث عن النمط في النص",
    "بحث_كامل(نمط, نص)     - مطابقة من البداية",
    "بحث_شامل(نمط, نص)     - كل التطابقات",
    "بحث_مكرر(نمط, نص)     - مكرر للتطابقات",
    "# استبدال (Substitution)",
    "استبدل(نمط, بديل, نص) - استبدال التطابقات",
    "استبدل_عدد(نمط, بديل, نص) - استبدال مع العدد",
    "# تقسيم (Splitting)",
    "قسم_نمطي(نمط, نص)     - تقسيم بالنمط",
    "# تجميع (Groups)",
    "مجموعة_نمطية(مطابقة, رقم=0) - مجموعة محددة من نتيجة بحث",
    "مجموعات_نمطية(مطابقة) - كل المجموعات من نتيجة بحث",
    "# مطابقة (Matching)",
    "مطابقة(نمط, نص)       - مطابقة كاملة",
    "# أخرى",
    "جمع_نمط(نمط)          - تجميع النمط (للأداء)",
    "هرب(نص)               - هروب الأحرف الخاصة",
    "# جاهزة (Ready-made)",
    "تحقق_نمط(نمط, نص)      - صواب لو النمط موجود",
    "استخرج_أول(نمط, نص)    - أول تطابق أو لا_شيء",
    "نمط_حروف_عربية / نمط_أرقام_عربية / نمط_بريد / نمط_رابط / نمط_موبايل_مصري",
]

# Common regex patterns (constants)
RE_CONSTANTS = {
    "نمط_رقم": "r'\\d'",
    "نمط_أرقام": "r'\\d+'",
    "نمط_حرف": "r'\\w'",
    "نمط_حروف": "r'\\w+'",
    "نمط_مسافة": "r'\\s'",
    "نمط_مسافات": "r'\\s+'",
    "نمط_أي_حرف": "r'.'",
    "نمط_بداية": "r'^'",
    "نمط_نهاية": "r'$'",
    "نمط_نقطة": "r'\\.'",
    "نمط_نجمة": "r'\\*'",
    "نمط_زائد": "r'\\+'",
    "نمط_علامة_استفهام": "r'\\?'",
    # أنماط جاهزة (Ready-made patterns)
    "نمط_حروف_عربية": "r'[\u0600-\u06FF]+'",
    "نمط_أرقام_عربية": "r'[٠-٩0-9]+'",
    "نمط_بريد": "r'[\\w.+-]+@[\\w-]+\\.[\\w.]+'",
    "نمط_رابط": "r'https?://[^\\s]+'",
    "نمط_موبايل_مصري": "r'01[0-9]{9}'",
}

RE_CONSTANT_PATTERN = r"(?<!\w)(" + "|".join(sorted(RE_CONSTANTS.keys(), key=len, reverse=True)) + r")(?!\s*\()(?!\w)"

# Import detection
IMPORT_NAME = "re"
IMPORT_CHECK = r"re\."
IMPORT_STATEMENT = ("import re; from core.libraries import registry as _apl_reg; "
                    "_apl_re = _apl_reg.module(next(e for e in _apl_reg.entries() if e['module'] == 're_funcs'))")


def test(pattern, text):
    """تحقق_نمط: هل النمط موجود في النص؟ (صواب/خطأ)"""
    return re.search(pattern, str(text)) is not None


def first(pattern, text):
    """استخرج_أول: أول تطابق كنص، أو لا_شيء لو مفيش."""
    m = re.search(pattern, str(text))
    return m.group(0) if m else None


def group(match, index=0):
    """مجموعة_نمطية: مجموعة من نتيجة re.search/re.match (لا_شيء لو المطابقة فاضية)."""
    return match.group(index) if match is not None else None


def groups(match):
    """مجموعات_نمطية: كل المجموعات كـ tuple (لا_شيء لو المطابقة فاضية)."""
    return match.groups() if match is not None else None
