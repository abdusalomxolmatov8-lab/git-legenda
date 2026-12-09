
from aiogram import types,filters,Router
rt = Router()
@rt.message(filters.Command("menyu"))
async def start_hand(msg: types.Message):
    await msg.answer("clublar haqida malumot : futbo'lchilar haqida malumot")




