from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from datetime import datetime
import jdatetime

# توکن ربات
BOT_TOKEN = "7959686586:AAHFT-aOJB0xzm5pf4P36z28A2b9w3-CvHU"

# تابع برای تبدیل تاریخ به شمسی
def get_persian_date():
    now = datetime.now()
    jalili_date = jdatetime.date.fromgregorian(
        day=now.day, 
        month=now.month, 
        year=now.year
    )
    return jalili_date.strftime("%Y/%m/%d")

# ایجاد کیبورد اصلی سوالات پرتکرار
def main_faq_keyboard():
    keyboard = [
        [InlineKeyboardButton("⏰ زمان آزمون من کی هست؟", callback_data="exam_time")],
        [InlineKeyboardButton("📊 نتیجه آزمون کتبی", callback_data="exam_result")],
        [InlineKeyboardButton("🔧 آزمون عملی من کی هست؟", callback_data="practical_exam")],
        [InlineKeyboardButton("🕘 ساعت و محل آزمون عملی", callback_data="exam_location")],
        [InlineKeyboardButton("🏫 سوالات مربوط به موسسه", callback_data="institute_questions")],
        [InlineKeyboardButton("📞 شماره تماس پرسنل", callback_data="contact_staff")],
        [InlineKeyboardButton("👨‍💼 شماره تماس مسئول فنی و حرفه ای", callback_data="contact_technical")],
        [InlineKeyboardButton("📜 مدرک مو چجوری دریافت کنم", callback_data="certificate")],
        [InlineKeyboardButton("🎫 کارت ورود به جلسه", callback_data="exam_card")],
        [InlineKeyboardButton("❌ کارت ورود به جلسه دانلود نمیشه", callback_data="card_problem")],
        [InlineKeyboardButton("📝 نمونه سوالات از کجا دریافت کنم", callback_data="sample_questions")],
    ]
    return InlineKeyboardMarkup(keyboard)

# ایجاد کیبورد بازگشت
def back_to_main_keyboard():
    keyboard = [
        [InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="main_menu")]
    ]
    return InlineKeyboardMarkup(keyboard)

# دستور استارت
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = """
    🌟 به ربات آموزشگاه فنی و حرفه ای ایده پاژ خوش آمدید! 🌟

    برای دریافت پاسخ سوالات پرتکرار، یکی از گزینه‌های زیر را انتخاب کنید:
    """
    await update.message.reply_text(welcome_text, reply_markup=main_faq_keyboard())

# هندلر کلیک روی دکمه‌های اینلاین
async def handle_button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    callback_data = query.data
    
    if callback_data == "exam_time":
        response = """
        ⏰ زمان آزمون من کی هست؟
        
        زمان آزمون شما توسط سازمان فنی و حرفه ای تعیین می‌گردد و معمولا بعد از پرداخت حق تعرفه ۱ الی ۲ ماه زمان خواهد برد.
        """
        await query.edit_message_text(response, reply_markup=back_to_main_keyboard())
    
    elif callback_data == "exam_result":
        keyboard = [
            [InlineKeyboardButton("🌐 مشاهده نتیجه آزمون", url="https://azmoon.portaltvto.com/result/result/index/1/80")],
            [InlineKeyboardButton("🔙 بازگشت", callback_data="main_menu")]
        ]
        response = """
        📊 نتیجه آزمون کتبی و شرایط قبولی به چه صورت است؟
        
        میتوانید از طریق سایت فنی و حرفه ای نتیجه آزمون خود را ببینید.
        شرایط قبولی در آزمون کتبی گرفتن حداقل نمره ۵۰ می‌باشد.
        
        در صورت مردودی به بخش آزمون مجدد کتبی مراجعه کنید و هزینه آزمون را پرداخت کنید.
        """
        await query.edit_message_text(response, reply_markup=InlineKeyboardMarkup(keyboard))
    
    elif callback_data == "practical_exam":
        response = """
        🔧 آزمون عملی من کی هست؟
        
        آزمون عملی در هر ماه توسط سازمان فنی و حرفه ای تعیین می‌گردد و اطلاع‌رسانی از طریق همین ربات انجام می‌گیرد.
        شرط حضور در آزمون عملی، قبولی در آزمون کتبی است.
        """
        await query.edit_message_text(response, reply_markup=back_to_main_keyboard())
    
    elif callback_data == "exam_location":
        response = """
        🕘 ساعت آزمون و محل آزمون عملی 
        
        ساعت ۹ صبح و در محل آموزشگاه ایده پاژ برگزار می‌گردد.
        نیازی به دریافت کارت ورود به جلسه نمی‌باشد.
        """
        await query.edit_message_text(response, reply_markup=back_to_main_keyboard())
    
    elif callback_data == "institute_questions":
        response = """
        🏫 سوالات مربوط به موسسه ایده پاژ
        
        لطفا با شماره موسسه تماس بگیرید:
        ساعت اداری ۹ الی ۲۰
        
        📞 ۰۵۱۳۸۴۵۲۳۸۶
        📞 ۰۵۱۳۸۴۰۱۵۵۶
        """
        await query.edit_message_text(response, reply_markup=back_to_main_keyboard())
    
    elif callback_data == "contact_staff":
        response = """
        📞 شماره تماس پرسنل ایده پاژ
        
        آقای سهیلی: [09359202990](tel:09359202990)
        --------------
        آقای عمرانی: [09355251039](tel:09355251039)
        -------------
        آقای سلطانی: [09371500714](tel:09371500714)
        --------------
        آقای چهارمحالی: [09152093244](tel:09152093244)
        --------------
        آقای ریاضی: [09330761741](tel:09330761741)
        --------------
        آقای صالح آبادی: [09389791122](tel:09389791122)
        --------------
        آقای اژدری: [09155465113](tel:09155465113)
        --------------
        خانم سیار: [09010702940](tel:09010702940)
        --------------
        آقای شبرنگی: [09051092940](tel:09051092940)
        
        """
        await query.edit_message_text(response, parse_mode='Markdown', reply_markup=back_to_main_keyboard())
    
    elif callback_data == "contact_technical":
        response = """
        👨‍💼 شماره تماس مسئول فنی و حرفه‌ای
        
        دینکو: [09301024593](tel:09301024593)
        
        لطفا در ساعت ۹ الی ۱۴ تماس بگیرید.
        """
        await query.edit_message_text(response, parse_mode='Markdown', reply_markup=back_to_main_keyboard())
    
    elif callback_data == "certificate":
        keyboard = [
            [InlineKeyboardButton("🌐 دریافت مدرک", url="https://idepazh.ir/blog/certificate-inquiry")],
            [InlineKeyboardButton("🔙 بازگشت", callback_data="main_menu")]
        ]
        response = """
        📜 مدرک مو چجوری دریافت کنم؟
        
        مدرک شما بعد از قبولی در آزمون کتبی با حداقل نمره ۵۰ و آزمون عملی با حداقل نمره ۷۸ به مدت حداکثر ۴۵ روز زمان خواهد برد.
        
        مدرک شما ۴۵ روز بعد از قبولی در آزمون عملی صادر می‌شود.
        """
        await query.edit_message_text(response, reply_markup=InlineKeyboardMarkup(keyboard))
    
    elif callback_data == "exam_card":
        keyboard = [
            [InlineKeyboardButton("🌐 دریافت کارت ورود به جلسه", url="https://azmoon.portaltvto.com/card/card/index/1/80")],
            [InlineKeyboardButton("🔙 بازگشت", callback_data="main_menu")]
        ]
        response = """
        🎫 کارت ورود به جلسه چجوری دریافت کنم؟
        
        لطفا ۱ روز قبل از آزمون اقدام به دانلود کارت کنید.
        """
        await query.edit_message_text(response, reply_markup=InlineKeyboardMarkup(keyboard))
    
    elif callback_data == "card_problem":
        today = get_persian_date()
        response = f"""
        ❌ کارت ورود به جلسه دانلود نمیشه؟
        
        به این نکات خوب دقت کنید:
        
        امروز {today}
        
        • اگر تاریخ آزمون شما یک روز قبل از تاریخ امروز می‌باشد لطفا از ساعت ۱۲ به بعد امتحان کنید.
        • در صورتی که باز هم با دریافت کارت مشکل مواجه شدید در روز آزمون ساعت ۷ به آدرس مشهد- میدان نمایشگاه بزرگراه آیت الله هاشمی رفسنجانی میدان خلیج فارس مجیدیه ۳۷- نبش صادقیه ۱۰ مراجعه کنید.
        • حتما قبل از هر اقدام مطمئن شوید آزمون کتبی دارید.
        """
        await query.edit_message_text(response, reply_markup=back_to_main_keyboard())
    
    elif callback_data == "sample_questions":
        keyboard = [
            [InlineKeyboardButton("🌐 دریافت نمونه سوالات", url="https://idepazh.ir/sample-professional-technical-questions/")],
            [InlineKeyboardButton("🔙 بازگشت", callback_data="main_menu")]
        ]
        response = """
        📝 نمونه سوالات از کجا باید دریافت کنم؟
        
        از طریق لینک زیر دوره خود را انتخاب کنید و نمونه سوالات را بخوانید.
        """
        await query.edit_message_text(response, reply_markup=InlineKeyboardMarkup(keyboard))
    
    elif callback_data == "main_menu":
        welcome_text = """
        🌟 به ربات آموزشگاه فنی و حرفه ای ایده پاژ خوش آمدید! 🌟

        برای دریافت پاسخ سوالات پرتکرار، یکی از گزینه‌های زیر را انتخاب کنید:
        """
        await query.edit_message_text(welcome_text, reply_markup=main_faq_keyboard())

# هندلر خطا
async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f"خطا: {context.error}")

def main():
    # ایجاد اپلیکیشن
    app = Application.builder().token(BOT_TOKEN).build()
    
    # اضافه کردن هندلرها
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CallbackQueryHandler(handle_button_click))
    
    # اضافه کردن هندلر خطا
    app.add_error_handler(error_handler)
    
    # شروع ربات
    print("✅ ربات آموزشگاه ایده پاژ در حال اجراست...")
    app.run_polling()

if __name__ == "__main__":
    main()