from  aiogram.types import ReplyKeyboardMarkup, KeyboardButton,InlineKeyboardMarkup,  InlineKeyboardButton

options = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='Film recommendation',callback_data='rec')],[InlineKeyboardButton(text='Buy a Ticket',callback_data='ticket')],[InlineKeyboardButton(text='Buy snacks',callback_data='snacks')]])
rec_opt = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='Yes')],[KeyboardButton(text='No')]])
snack_opt = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Food")],[KeyboardButton(text="Drinks")]])
snack_opt1 = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Popcorn"),KeyboardButton(text="Chips"), KeyboardButton(text='nachos')],[KeyboardButton(text="Nuts"), KeyboardButton(text="Pretzels"),KeyboardButton(text="Pizza")]])
drink_opt = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Juice"),KeyboardButton(text="Water"), KeyboardButton(text="Fanta")],[KeyboardButton(text="Sprite"), KeyboardButton(text="Cola"),KeyboardButton(text="Cola-Zero")]])
size_opt = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Large"),KeyboardButton(text="Medium"), KeyboardButton(text='Small')]])