from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes, ConversationHandler

# States
PHOTO, NAME, PRICE, SIZE, STATUS = range(5)

# Your channel username
CHANNEL_USERNAME = "@YonaelKidsFashion"  # replace with your actual channel

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome! Send /cancel anytime to stop.\nPlease send the product photo first."
    )
    return PHOTO

async def get_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.photo:
        photo_file = await update.message.photo[-1].get_file()
        context.user_data['photo_file_id'] = photo_file.file_id
        await update.message.reply_text("Got the photo! What's the product name?")
        return NAME
    else:
        await update.message.reply_text("Please send a valid photo.")
        return PHOTO

async def get_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['name'] = update.message.text
    await update.message.reply_text("Enter the price (ETB will be added automatically):")
    return PRICE

async def get_price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['price'] = update.message.text
    await update.message.reply_text("Enter the size:")
    return SIZE

async def get_size(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['size'] = update.message.text
    await update.message.reply_text("Is this a new product or already available? (reply 'new' or 'existing')")
    return STATUS

async def get_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    status = update.message.text.lower()
    name = context.user_data['name']
    price = context.user_data['price']
    size = context.user_data['size']
    photo_file_id = context.user_data['photo_file_id']

    if status == 'new':
        description = f"🔥 New Arrival: {name}!\n" \
                      f"Available Size: {size}\n" \
                      f"Price: {price} ETB only!\n" \
                      f"📌 Delivery available for Addis Ababa\n" \
                      f"🏬 Store located around 24\n" \
                      f"📩 DM to order now: @yonaelkidsfashionn or call 0911471040"
    else:
        description = f"✨ Don’t miss this: {name}!\n" \
                      f"Available Size: {size}\n" \
                      f"Price: {price} ETB only!\n" \
                      f"📌 Delivery available for Addis Ababa\n" \
                      f"🏬 Store located around 24\n" \
                      f"📩 DM to order now: @yonaelkidsfashionn or call 0911471040"

    # Send photo + description to your channel
    await context.bot.send_photo(chat_id=CHANNEL_USERNAME, photo=photo_file_id, caption=description)
    await update.message.reply_text(
        "Product posted successfully!\n\nSend the next product photo or /cancel to stop."
    )
    
    # Clear previous product data but stay in PHOTO state
    context.user_data.clear()
    return PHOTO  # loop back to start for the next product

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Process canceled.")
    return ConversationHandler.END

if __name__ == '__main__':
    import os

BOT_TOKEN = os.environ.get(" 8238931011:AAFoBHwKSo81pUYEm6W7uCnp92ZlBwGUvL0")
app = ApplicationBuilder().token( 8238931011:AAFoBHwKSo81pUYEm6W7uCnp92ZlBwGUvL0).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('start', start)],
        states={
            PHOTO: [MessageHandler(filters.PHOTO, get_photo)],
            NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_name)],
            PRICE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_price)],
            SIZE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_size)],
            STATUS: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_status)],
        },
        fallbacks=[CommandHandler('cancel', cancel)]
    )

    app.add_handler(conv_handler)
    print("Bot is running...")
    app.run_polling()


