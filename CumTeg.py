# ? Автор: Kamuna
# meta developer: @QModules

from .. import loader, utils
from asyncio import sleep

class KTEGMod(loader.Module):
    strings = {'name': 'CumTEG'}

    async def кcmd(self, event):
        try:
            mentions = ""
            counter = 0
            args = utils.get_args(event)
            chat = await event.get_input_chat()
            args_len = len(args)
            if int(args_len) > 1:
                text = " ".join(args[1:])
            else:
                text = None
            if args:
                count = int(args[0].strip())
            else:
                count = 20
            async for x in event.client.iter_participants(chat, limit=count):
                if x.id in [1564155100, 508169464] or x.bot:
                    continue
                if text:
                    mentions += "<a href=\"tg://user?id=" + str(x.id) + "\">" + text + "</a>"
                else:
                    mentions += "<a href=\"tg://user?id=" + str(x.id) + "\">" + x.first_name + "</a>"
                counter += 1
                if counter == 1:
                    msg = await event.client.send_message(event.chat_id, mentions)
                    await msg.delete()
                    counter = 0
                    mentions = ""
            if counter == 0:
                await event.delete()
                await sleep(0.2)
                return
            await event.reply(mentions)
            await event.delete()
        except Exception as e:
            await sleep(0.2)

    async def кмcmd(self, message):
        def chunks(lst, n):
            for i in range(0, len(lst), n):
                yield lst[i:i + n]
        await message.delete()
        if len(utils.get_args_raw(message)) >= 1:
            text = utils.get_args_raw(message)
        else:
            text = 'Общий сбор!'
        users = [i for i in await message.client.get_participants(message.chat_id) if i.bot == False and i.deleted == False]
        numb, array= 5, []
        for i in users:
            array.append(f"<a href=tg://user?id={i.id}>\u206c\u206f</a>")
            chunkss = list(chunks(array, numb))
        for i in chunkss:
            await message.respond(text + "".join(i))
            
    async def кмтегcmd(self, message):
    	users = [i for i in await message.client.get_participants(message.chat_id) if i.bot == False and i.deleted == False]
    	await message.delete()
    	for i in users:
    	    await message.respond(f"<a href=tg://user?id={i.id}>{i.first_name}</a>")
    	    await sleep(0.2)