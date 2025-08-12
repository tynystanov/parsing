import telebot
from telebot import types
import csv
import psycopg2


con = psycopg2.connect(database = 'magaz',user = 'admin1',password = '1234',host = 'localhost',port = '5432')
cur = con.cursor()
con.autocommit = True


bot = telebot.TeleBot('8116789060:AAHUmzAfbbO6QbLxUqm-KD5Xwu0DULfiYq4')

def products_csv(filename):
    products = []
    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            products.append({
                'title': row['title'],
                'price': row['price'],
                'article': row['article']
            })
    return products

products = products_csv('enterweb-kamery_bishkek.csv')
user_positions = {} 

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.KeyboardButton("О нас")
    item2 = types.KeyboardButton("Наша продукция")
    item3 = types.KeyboardButton("Контакты")
    markup.add(item1, item2, item3)

    bot.send_message(message.chat.id, "<b>Привет! Я бот покупок. Выберите действие:</b>", reply_markup=markup,parse_mode='html')

@bot.message_handler(content_types=['text'])
def handle_text(message):
   
    if message.text == "О нас":
        bot.send_message(message.chat.id, "<b>Мы - компания, которая занимается продажей интернет товаров.</b>", parse_mode='html')
    elif message.text == "Наша продукция":
        markup = types.InlineKeyboardMarkup()
        a1 = types.InlineKeyboardButton("ДАЛЕЕ", callback_data="dalee")
        a2 = types.InlineKeyboardButton("КУПИТЬ", callback_data="cupit")
        markup.add(a1, a2)
        bot.send_message(message.chat.id,"Выберите действие",reply_markup=markup, parse_mode='html')
    elif message.text == "Контакты":
        bot.send_message(message.chat.id, "<b>Вы можете связаться с нами по телефону: +996 700 100 100</b>", parse_mode='html')
       
    elif message.text not in ["О нас", "Наша продукция", "Контакты"]:
        new_text = message.text.split()
        cur.execute("INSERT INTO pro (name, phone, product) VALUES (%s, %s, %s)", (new_text[0], new_text[1], new_text[2]))
        bot.send_message(message.chat.id, "<b>Ваши данные успешно сохранены!</b>", parse_mode='html')



@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    user_id = call.from_user.id
    if user_id not in user_positions:
        user_positions[user_id] = 0
    
    if call.data == "dalee":
        index = user_positions[user_id]
        if index >= len(products):
            bot.send_message(call.message.chat.id, "Больше товаров нет.")
            return

        product = products[index]

        
        markup = types.InlineKeyboardMarkup()
        a1 = types.InlineKeyboardButton("ДАЛЕЕ", callback_data="dalee")
        a2 = types.InlineKeyboardButton("КУПИТЬ", callback_data="cupit")
        markup.add(a1, a2)
        bot.send_message(
            call.message.chat.id,
            f"<b>{product['title']}</b>\n\nЦена: {product['price']}\n{product['article']}",
            parse_mode='html',
            reply_markup=markup
        )
        user_positions[user_id] += 1
    
    elif call.data == "cupit":
        bot.send_message(call.message.chat.id, "<b>\nВВЕДИТЕ ИМЯ:\nТЕЛЕФОН: \nНАЗВАНИЕ ТОВАРА</b>", parse_mode='html')



bot.polling(none_stop=True)

