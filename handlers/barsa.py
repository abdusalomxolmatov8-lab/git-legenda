from aiogram import types,filters,Router
rasmlar = [
    "https://www.google.com/imgres?q=real%20madrid&imgurl=https%3A%2F%2Fplay-lh.googleusercontent.com%2FTWH3m5pdw62gA8Ml6hjaDsbcMTAhSyhF0I_XnRQp60TTkvifGFQLBzxvxy7Te-ohr_E%3Dw3840-h2160-rw&imgrefurl=https%3A%2F%2Fplay.google.com%2Fstore%2Fapps%2Fdev%3Fid%3D8475645928530194529%26hl%3Dru&docid=0E4eIinFSa2vBM&tbnid=-oinGi1eHIltRM&vet=12ahUKEwiZ3aXH-sCYAxVtQvEDHYRgCRsQnPAOegUI4wEQAA..i&w=3840&h=2160&hcb=2&ved=2ahUKEwiZ3aXH-sCYAxVtQvEDHYRgCRsQnPAOegUI4wEQAA",
    "https://www.google.com/imgres?q=real%20madrid&imgurl=https%3A%2F%2Fpbs.twimg.com%2Fprofile_banners%2F14872237%2F1795611323&imgrefurl=https%3A%2F%2Fx.com%2Frealmadrid&docid=Ia1BjK6HTMuDbM&tbnid=4lneq6axECiLaM&vet=12ahUKEwiZ3aXH-sCYAxVtQvEDHYRgCRsQnPAOegUI5QUQAA..i&w=1500&h=500&hcb=2&itg=1&ved=2ahUKEwiZ3aXH-sCYAxVtQvEDHYRgCRsQnPAOegUI5QUQAA",
]
rt = Router()
@rt.message(filters.Command("rasm"))
async def barsa_hand(msg: types.Message):
    await msg.reply("real legenda")

    await msg.answer_photo(rasmlar[0],caption="real madrid fotball club")
    await msg.answer_photo(rasmlar[1])
    await msg.forward(8040552323)




