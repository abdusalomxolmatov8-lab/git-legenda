
from aiogram import types, filters, Router
from aiogram.types import FSInputFile
from pathlib import Path

rt = Router()

@rt.message(filters.Command("rasm"))
async def real_hand(msg: types.Message):
    photo = FSInputFile(
        Path(__file__).parent / "images" / "img.png"
    )

    await msg.answer_photo(
        photo=photo,
        caption="qancha kerak uka  ⚽"
    )
