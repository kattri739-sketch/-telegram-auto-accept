import os
from telegram import Update
from telegram.ext import (
    Application,
    ChatJoinRequestHandler,
    ContextTypes,
)

async def approve_request(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    request = update.chat_join_request

    await context.bot.approve_chat_join_request(
        chat_id=request.chat.id,
        user_id=request.from_user.id
    )

    print("Join request approved!")

def main():
    token = os.environ["BOT_TOKEN"]

    app = Application.builder().token(token).build()

    app.add_handler(
        ChatJoinRequestHandler(approve_request)
    )

    app.run_polling()

if __name__ == "__main__":
    main()
