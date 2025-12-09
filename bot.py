from telegram import Update, ReplyKeyboardMarkup, InputMediaPhoto
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# List of projects
PROJECTS = ["Bole Project", "Gerji Project", "CMC Project"]

projects_keyboard = ReplyKeyboardMarkup(
    [[proj] for proj in PROJECTS],
    resize_keyboard=True
)

# Options after selecting a project
project_options = [
    ["Legal Documents", "Property Map"],
    ["Property Photos", "General Info"],
    ["Contact", "🔙 Change Project"]
]

options_keyboard = ReplyKeyboardMarkup(project_options, resize_keyboard=True)

# Project data (example)
PROJECT_DATA = {
    "Bole Project": {
        "legal": "📄 Legal documents for Bole Project:\n(Link or PDF here)",
        "map": "bole_map.jpg",
        "photos": ["bole1.jpg", "bole2.jpg"],
        "info": "Area: 120 sqm\nPrice: 5 million\nLocation: Bole",
        "contact": "📞 Contact: +251 9xxxxxxx"
    },
    "Gerji Project": {
        "legal": "📄 Legal documents for Gerji Project:\n(Link or PDF here)",
        "map": "gerji_map.jpg",
        "photos": ["gerji1.jpg", "gerji2.jpg"],
        "info": "Area: 100 sqm\nPrice: 4 million\nLocation: Gerji",
        "contact": "📞 Contact: +251 8xxxxxxx"
    },
    "CMC Project": {
        "legal": "📄 Legal documents for CMC Project:\n(Link or PDF here)",
        "map": "cmc_map.jpg",
        "photos": ["cmc1.jpg", "cmc2.jpg"],
        "info": "Area: 150 sqm\nPrice: 6 million\nLocation: CMC",
        "contact": "📞 Contact: +251 7xxxxxxx"
    },
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        "Welcome! Please choose a project:",
        reply_markup=projects_keyboard
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    # First step: user must choose a project
    if "selected_project" not in context.user_data:
        if text in PROJECTS:
            context.user_data["selected_project"] = text
            await update.message.reply_text(
                f"You selected: {text}\nWhat would you like to view?",
                reply_markup=options_keyboard
            )
        else:
            await update.message.reply_text(
                "Please select a project from the list:",
                reply_markup=projects_keyboard
            )
        return

    # Project selected
    project = context.user_data["selected_project"]
    data = PROJECT_DATA[project]

    # Change project button
    if text == "🔙 Change Project":
        context.user_data.clear()
        await update.message.reply_text(
            "Project changed.\nPlease choose a new project:",
            reply_markup=projects_keyboard
        )
        return

    # Other options
    if text == "Legal Documents":
        await update.message.reply_text(data["legal"])

    elif text == "Property Map":
        await update.message.reply_photo(open(data["map"], "rb"))

    elif text == "Property Photos":
        media_group = [InputMediaPhoto(open(photo, "rb")) for photo in data["photos"]]
        await update.message.reply_media_group(media_group)

    elif text == "General Info":
        await update.message.reply_text(data["info"])

    elif text == "Contact":
        await update.message.reply_text(data["contact"])

    else:
        await update.message.reply_text(
            "Please choose an option from the menu.",
            reply_markup=options_keyboard
        )

def main():
    TOKEN = "PUT_YOUR_BOT_TOKEN_HERE"

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Real Estate Bot is running in English...")
    app.run_polling()

if __name__ == "__main__":
    main()
