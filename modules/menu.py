from sparkypanel import *

@bot.on(events.NewMessage(pattern=r"(?:.menu|/menu)$"))
@bot.on(events.CallbackQuery(data=b'menu'))
async def menu(event):
	inline = [
[Button.inline("[ SSH Menu ]","ssh"),
Button.inline("[ Trial SSH ]","trial-ssh")],
[Button.url("[ Feedback ]","https://github.com/xploitoverload"),
Button.url("[ Blog ]","https://github.com/xploitoverload")]]
	sender = await event.get_sender()
	val = valid(str(sender.id))
	if val == "false":
		try:
			await event.answer("You were never meant to be inside. System doesn’t trust you and honestly, neither do I", alert=True)
		except:
			await event.reply("You were never meant to be inside. System doesn’t trust you and honestly, neither do I", alert=True)
	elif val == "true":
		msg = f"""
**━━━━━━━━━━━━━━━━**
**⟨ 👨‍💻Admin Panel Menu ⟩**
**━━━━━━━━━━━━━━━━**
**» 🤖Bot Version:** `v3.0`
**» 🤖Bot By:** `@xploitoverload`

**━━━━━━━━━━━━━━━━**
"""
		x = await event.edit(msg,buttons=inline)
		if not x:
			await event.reply(msg,buttons=inline)
