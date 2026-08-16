import asyncio
import re
import hashlib
from datetime import datetime, timedelta

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
from aiohttp import ClientSession
from dotenv import load_dotenv

import os

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))
GROUP_ID = int(os.getenv("GROUP_ID"))

API_TOKEN = os.getenv("API_TOKEN")
API_URL = os.getenv("API_URL")

bot = Bot(BOT_TOKEN)
dp = Dispatcher()
