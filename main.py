#!/usr/bin/env python3
import asyncio
import logging
import os
import pathlib
import shutil
import sys
import tempfile

from telegram import MessageEntity, Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
from yt_dlp import YoutubeDL

logger = logging.getLogger(__name__)


def download(url: str, directory: str):
    data = {}

    def hook(p):
        data["filename"] = f"{p['info_dict']['id']}.{p['info_dict']['ext']}"

    params = {
        "postprocessor_hooks": [hook],
        "outtmpl": "%(id)s.%(ext)s",
        "paths": {"home": directory},
    }
    if pathlib.Path("cookies.txt").exists():
        # yt-dlp rewrites its cookie file, so give each download its own copy
        params["cookiefile"] = shutil.copy("cookies.txt", directory)
    with YoutubeDL(params=params) as ydl:
        data["retcode"] = ydl.download([url])

    return data


async def handler(update: Update, context):
    urls = context.args or list(
        update.message.parse_entities([MessageEntity.URL]).values()
    )
    logger.info(urls)
    for url in urls:
        try:
            with tempfile.TemporaryDirectory() as directory:
                data = await asyncio.to_thread(download, url, directory)
                logger.debug(f"{data=}")

                video = pathlib.Path(directory, data["filename"])
                await update.message.reply_video(video, do_quote=True)
        except Exception:
            logger.exception(f"Failed to send {url}")
            await update.message.reply_text(
                f"Couldn't download this: {url}", do_quote=True
            )


def main(token: str, allowed_users: list[str]):
    app = ApplicationBuilder().token(token).concurrent_updates(True).build()

    allowed = filters.User(username=allowed_users)
    app.add_handler(CommandHandler("download", handler, filters=allowed))
    app.add_handler(
        MessageHandler(allowed & filters.Entity(MessageEntity.URL), handler)
    )

    app.run_polling()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    # httpx logs request URLs, which contain the bot token
    logging.getLogger("httpx").setLevel(logging.WARNING)

    if not (token := os.environ.get("TOKEN")):
        sys.exit("TOKEN is not set")
    if not (allowed_users := os.environ.get("ALLOWED_USERS")):
        sys.exit("ALLOWED_USERS is not set")
    main(token=token, allowed_users=allowed_users.split(","))
