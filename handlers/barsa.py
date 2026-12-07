
from aiogram import types,filters,Router
rt = Router()
@rt.message(filters.Command("barsa"))
async def barsa_hand(msg: types.Message):
    await msg.answer("bot kamanda")
