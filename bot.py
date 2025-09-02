import os
os.system("pip install python-telegram-bot")

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# ضع التوكن الخاص بك هنا
TOKEN = "8323627466:AAEQoDlyHPKOhPNciYM1ag4bkgfgH3DtSJI"

# أزرار المواد
materials_buttons = [
    ["رياضيات جبر", "رياضيات هندسة"],
    ["اللغة العربية", "العلوم"],
    ["الفيزياء", "الكيمياء"],
    ["كتاب انكليزي أزرق", "كتاب انكليزي ملون"],
    ["فرنسي", "جغرافية"],
    ["تاريخ", "ديانة"]
]

# هنا مستقبلاً ممكن تضيف الصفحات أو الصور لكل مادة
materials_content = {
    "رياضيات جبر": {},
    "رياضيات هندسة": {},
    "اللغة العربية": {},
    "العلوم": {},
    "الفيزياء": {},
    "الكيمياء": {},
    "كتاب انكليزي أزرق": {},
    "كتاب انكليزي ملون": {},
    "فرنسي": {},
    "جغرافية": {},
    "تاريخ": {},
    "ديانة": {}
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton(name, callback_data=name) for name in row] for row in materials_buttons]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "📚 مرحبا بك في البوت الرسمي الخاص لطلاب صف ثامن مدرسة المتفوقين الثانية.\n\n"
        "✅ هذا البوت يتضمن كل ما يتم كتابته على الدفتر أو الكتاب باليوم، "
        "بمجرد الضغط على المادة ورقم الصفحة أو اسم الدرس الذي تريده.",
        reply_markup=reply_markup
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    material = query.data
    await query.message.reply_text(f"لقد اخترت: {material}\n📖 قريباً ستتم إضافة الصفحات والدروس هنا.")

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))

    app.run_polling()

if __name__ == '__main__':
    main()