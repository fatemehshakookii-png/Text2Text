from django import template
from texttools.models import TextRecord

register = template.Library()

# 1. کوتاه کردن متن پس از تعداد مشخصی کاراکتر
@register.filter
def truncate_chars(value, arg):
    return value[:int(arg)]

# 2. تبدیل اولین حرف هر کلمه به حروف بزرگ
@register.filter
def capitalize_words(value):
    return value.title()

# 3. جایگزین کردن کلمات مشخص با عبارت دلخواه (فرمت: "قدیمی,جدید")
@register.filter
def replace_words(value, arg):
    old, new = arg.split(',')
    return value.replace(old, new)

# 4. محاسبه تعداد کلمات یک متن
@register.filter
def count_words(value):
    return len(value.split())

# 5. تگ ساده برای نمایش تعداد کل متن‌ها
@register.simple_tag
def get_total_texts():
    return TextRecord.objects.count()

# 6. تگ Inclusion برای نمایش ۳ متن آخر
@register.inclusion_tag('recent_texts.html')
def show_recent_texts():
    recent = TextRecord.objects.order_by('-created_at')[:3]
    return {'recent_texts': recent}