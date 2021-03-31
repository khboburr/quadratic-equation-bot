from telegram.ext import Updater, CommandHandler, CallbackContext,CallbackQueryHandler, MessageHandler, Filters
from telegram import ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton
from math import sqrt
buttons = ReplyKeyboardMarkup([['Statistics'],['Show users'],["Show users' ID"]],resize_keyboard=True)
l2 = []

buttons_photo=[
    [
        InlineKeyboardButton('Jo\'natish',callback_data='ha1'),
        InlineKeyboardButton("Bekor qilish",callback_data='yo\'q')
    ]
]
buttons_video=[
    [
        InlineKeyboardButton('Jo\'natish',callback_data='ha2'),
        InlineKeyboardButton("Bekor qilish",callback_data='yo\'q')
    ]
]
buttons_audio=[
    [
        InlineKeyboardButton('Jo\'natish',callback_data='ha3'),
        InlineKeyboardButton("Bekor qilish",callback_data='yo\'q')
    ]
]

buttons_text=[
    [
        InlineKeyboardButton('Jo\'natish',callback_data='ha4'),
        InlineKeyboardButton("Bekor qilish",callback_data='yo\'q')
    ]
]



l = []
i2_l = []
i_l = []

def start(update,context):
    if update.message.from_user.id==0:
        update.message.reply_text("Salom, men kvadrat tenglama hisoblovchi botman.Menga kvadrat tenglamani a,b,c hadlarini ishorasi bilan namunadagidek yozib yuboring.\n\n Namuna: a = 1, b = -1, c = 1",reply_markup=buttons)
    else:
        update.message.reply_text("Salom, men kvadrat tenglama hisoblovchi botman.Menga kvadrat tenglamani a,b,c hadlarini ishorasi bilan namunadagidek yozib yuboring.\n\n Namuna: a = 1, b = -1, c = 1")
    global i_l
    global l2
    global i2_l


    f = open('ID.txt', 'a')
    f.write(','+str(f'{update.message.from_user.name}={update.message.from_user.id}'))
    f.close()
    f = open('ID.txt','r')
    a = f.read()

    i_l=a.split(',')
    i_l.pop(0)
    i_l = list(set(i_l))
    f.close()
    
    f2 = open('id2.txt', 'a')
    f2.write(','+str(update.message.from_user.id))
    f2.close()
    f2 = open('id2.txt','r')
    b = f2.read()

    i2_l=b.split(',')
    i2_l.pop(0)
    i2_l = list(set(i2_l))
    f2.close()
    

    
def Information(update,context):


    query = update.callback_query
    query.message.delete()

    if query.data=='ha1':

        for i in i2_l:

            try:

                update.effective_user.id = i
                context.bot.send_photo(update.effective_user.id, photo=open('.jpg', 'rb'), caption=cr)

            except:
                update.effective_user.id=0
                context.bot.send_message(update.effective_user.id, text='ERROR')
    elif query.data=='yo\'q':
        context.bot.send_message(update.effective_user.id,text = '⬅️Back',reply_markup=buttons)
    elif query.data=='ha2':

        for i in i2_l:

            try:

                update.effective_user.id = i
                context.bot.send_video(update.effective_user.id, video=open('.mp4', 'rb'), caption=cv)

            except:
                update.effective_user.id=0
                context.bot.send_message(update.effective_user.id, text='ERROR')
    elif query.data=='ha3':

        for i in i2_l:

            try:

                update.effective_user.id = i
                context.bot.send_audio(update.effective_user.id, audio=open('.mp3', 'rb'), caption=ca)

            except:
                update.effective_user.id=0
                context.bot.send_message(update.effective_user.id, text='ERROR')
    elif query.data=='ha4':
        print(r_text)
        for i in i2_l:

            try:

                update.effective_user.id = i
                context.bot.send_message(update.effective_user.id, text=r_text)

            except:
                update.effective_user.id=0
                context.bot.send_message(update.effective_user.id, text='ERROR')





def solve(update,context):
    msg = update.message.text
    x1_str = ''
    x2_str = ''
    D_str = ''
    if msg=='Statistics' and update.message.from_user.id==0:        
        update.message.reply_text(f"Number of users = {len(set(i2_l))}",reply_markup=buttons)
    elif msg == "Show users' ID" and update.message.from_user.id==0:
        update.message.reply_text(list(set(i2_l)))
    elif msg =='/developer':
        update.message.reply_text('👨‍💻: @bobur_khamzayev')
    elif msg =='Show users' and update.message.from_user.id == 0:
        try:
            update.message.reply_text(list(set(i_l)),reply_markup=buttons)
        except:
            msg2 = list(set(i_l))
            a = len(msg2)//2
            update.message.reply_text(msg2[:a],reply_markup=buttons)
            update.message.reply_text(msg2[a:],reply_markup=buttons)

    elif  msg[:3]=='rbt' and update.message.from_user.id==0:
        global r_text
        r_text = msg[4:]
        update.message.reply_text(r_text,reply_markup=InlineKeyboardMarkup(buttons_text))



    else:
        msg0 = update.message.text
        msg = msg0.split(',')
        a_list = []
        b_list = []
        c_list = []

        for i in msg:
            if 'a' in i:
                a_list.append(i)
                astr = str(a_list)
            elif 'b' in i:
                b_list.append(i)
                bstr = str(b_list)
            elif 'c' in i:
                c_list.append(i)
                cstr = str(c_list)


        if a_list != [] and b_list != [] and c_list != []  and '=' in astr and '=' in bstr and '=' in cstr:
            a_str = ''.join(a_list)
            finding_a = a_str.index('=')
            a = int(a_str[finding_a+1:])

            b_str = ''.join(b_list)
            finding_b = b_str.index('=')
            b = int(b_str[finding_b+1:])

            c_str = ''.join(c_list)
            finding_c = c_str.index('=')
            c = int(c_str[finding_c+1:])


        else:
            update.message.reply_text("Hadlarni namunadagidek jo'nating!!!\n\n Namuna: a = 1, b = -1, c = 1")




        d = pow(b, 2) + (-4*a*c)
        if d >= 0:
            D = sqrt(d)
            if D >= 0 or D == 0:
                x1 = (-b+D)/(2*a)
                x2 = (-b-D)/(2*a)
                D_str = str(D)
                x1_str = str(x1)
                x2_str = str(x2)
                nuqta_topish = D_str.index('.')
                x1_nuqta = x1_str.index('.')
                x2_nuqta = x2_str.index('.')



                if x1 != x2:
                    if len(D_str[nuqta_topish+1:]) != 1:
                        D = '√'+str(d)
                        x1 = f'({-b}+{D}) / {2*a}'
                        x2 = f'({-b}-{D}) / {2*a}'
                    elif len(D_str[nuqta_topish+1:]) ==1:
                        D = float(D_str)
                        D = int(D)

                        if len(x1_str[x1_nuqta+1:]) == 1:
                            x1 = float(x1_str)
                            x1 = int(x1)
                            x1 = (-b+D) / (2*a)
                            x1_str = str(x1)

                            if x1_str[0] == '0':
                                x1 = float(x1_str)

                            else:
                                x1 = float(x1_str)
                                x1 = int(x1)


                        if len(x2_str[x2_nuqta+1:]) == 1:
                            x2 = float(x2_str)
                            x2 = int(x2)
                            x2 =(-b-D) / (2*a)
                            x2_str = str(x2)
                            if x2_str[0] == '0':
                                x2 = float(x2_str)
                                print(x2)
                            else:
                                x2 = float(x2_str)
                                x2 = int(x2)


                    update.message.reply_html(f'x1 = <i>{x1}</i>\n\nx2 = <i>{x2}</i>')

                else:
                    if len(D_str[nuqta_topish+1:]) !=1:
                        D = '√'+str(d)
                        x1 = f'({-b}+{D}) / {2*a}'

                    elif len(D_str[nuqta_topish+1:]) ==1:
                        D = float(D_str)
                        D = int(D)
                        if len(x1_str[x1_nuqta+1:]) == 1:
                            x1 = float(x1_str)
                            x1 = int(x1)
                            x1 = (-b+D) / (2*a)
                            x1_str = str(x1)
                            if x1_str[0] == '0':
                                x1 = float(x1_str)

                            else:
                                x1 = float(x1_str)
                                x1 = int(x1)
                    update.message.reply_html(f'x = <i>{x1}</i>')
        else:
            text = 'Bu kvadrat tenglama yechimga ega emas'

            update.message.reply_text(text)

def receive_photo(update,context):


    if update.message.from_user.id == 0 and update.message.caption[:3]=='rbr':
        msg = update.message.photo[-1].get_file()
        msg.download(".jpg")
        global cr
        cr = update.message.caption[4:]
        update.message.reply_photo(photo=open('.jpg','rb'),caption=cr,reply_markup=InlineKeyboardMarkup(buttons_photo))



    else:
        update.message.reply_text("Hadlarni namunadagidek jo'nating!!!\n\n Namuna: a = 1, b = -1, c = 1")


def receive_video(update,context):

    if update.message.from_user.id == 0 and update.message.caption[:3]=='rbv':
        msg = update.message.video.get_file()
        msg.download('.mp4')
        global cv
        cv = update.message.caption[4:]
        update.message.reply_video(video=open('.mp4','rb'),caption=cv,reply_markup=InlineKeyboardMarkup(buttons_video))


    else:
        update.message.reply_text("Hadlarni namunadagidek jo'nating!!!\n\n Namuna: a = 1, b = -1, c = 1")

def receive_audio(update,context):


    if update.message.from_user.id == 0 and update.message.caption[:3]=='rba':
        msg = update.message.audio.get_file()
        msg.download('.mp3')
        global ca
        ca = update.message.caption[4:]
        update.message.reply_audio(audio=open('.mp3','rb'),caption=ca,reply_markup=InlineKeyboardMarkup(buttons_audio))


    else:
        update.message.reply_text("Hadlarni namunadagidek jo'nating!!!\n\n Namuna: a = 1, b = -1, c = 1")





updater = Updater('REMOVED_BOT_TOKEN')

updater.dispatcher.add_handler(CommandHandler('start',start))

updater.dispatcher.add_handler(MessageHandler(Filters.photo, receive_photo))
updater.dispatcher.add_handler(MessageHandler(Filters.audio, receive_audio))
updater.dispatcher.add_handler(MessageHandler(Filters.video, receive_video))

updater.dispatcher.add_handler(CallbackQueryHandler(Information))
updater.dispatcher.add_handler(MessageHandler(Filters.text, solve))

updater.start_polling()
updater.idle()
