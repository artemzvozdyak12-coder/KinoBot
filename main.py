import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from dotenv import load_dotenv
import os
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from app.keyboards import *
import requests
import random
load_dotenv()

TOKEN = os.getenv('BOT_TOKEN')
bot = Bot(token=TOKEN)
dp = Dispatcher()
ADMIN_ID = os.getenv('ADMIN_ID')
@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Hello, I'm Your bot that works in the film area.", reply_markup=options)

@dp.callback_query(F.data == 'snacks')
async def snacks(callback: CallbackQuery):
    await callback.message.answer('What type?', reply_markup=snack_opt)

@dp.message(F.text == 'Food')
async def food(message: Message):
    await message.answer('Choose:', reply_markup=snack_opt1)

@dp.message(F.text == 'Drinks')
async def food(message: Message):
    await message.answer('Choose:', reply_markup=drink_opt)

@dp.message(F.text == 'Popcorn')
async def size(message: Message):
    await message.answer('Which Size',reply_markup=size_opt)
    await message.answer('Next?',reply_markup=snack_opt)

@dp.message(F.text == 'Chips')
async def size(message: Message):
    await message.answer('Which Size',reply_markup=size_opt)
    await message.answer('Next?',reply_markup=snack_opt)

@dp.message(F.text == 'nachos')
async def size(message: Message):
    await message.answer('Which Size',reply_markup=size_opt)
    await message.answer('Next?',reply_markup=snack_opt)

@dp.message(F.text == 'Nuts')
async def size(message: Message):
    await message.answer('Which Size',reply_markup=size_opt)
    await message.answer('Next?',reply_markup=snack_opt)

@dp.message(F.text == 'Pretzels')
async def size(message: Message):
    await message.answer('Which Size',reply_markup=size_opt)
    await message.answer('Next?',reply_markup=snack_opt)

@dp.message(F.text == 'Pizza')
async def size(message: Message):
    await message.answer('Which Size',reply_markup=size_opt)
    await message.answer('Next?',reply_markup=snack_opt)

@dp.message(F.text == 'Cola')
async def size(message: Message):
    await message.answer('Which Size',reply_markup=size_opt)
    await message.answer('Next?',reply_markup=snack_opt)

@dp.message(F.text == 'Cola-Zero')
async def size(message: Message):
    await message.answer('Which Size',reply_markup=size_opt)
    await message.answer('Next?',reply_markup=snack_opt)

@dp.message(F.text == 'Sprite')
async def size(message: Message):
    await message.answer('Which Size',reply_markup=size_opt)
    await message.answer('Next?',reply_markup=snack_opt)

@dp.message(F.text == 'Water')
async def size(message: Message):
    await message.answer('Which Size',reply_markup=size_opt)
    await message.answer('Next?',reply_markup=snack_opt)

@dp.message(F.text == 'Juice')
async def size(message: Message):
    await message.answer('Which Size',reply_markup=size_opt)
    await message.answer('Next?',reply_markup=snack_opt)

@dp.message(F.text == 'Fanta')
async def size(message: Message):
    await message.answer('Which Size',reply_markup=size_opt)
    await message.answer('Next?',reply_markup=snack_opt)

@dp.callback_query(F.data == 'rec')
async def recommendation(callback: CallbackQuery):
    global a
    response = {
        1: requests.get('https://www.omdbapi.com/?t=Avengers%3A+Endgame&apikey=7771bcb0'),
        2: requests.get('https://www.omdbapi.com/?t=Back+To+The+Future&apikey=7771bcb0'),
        3: requests.get('https://www.omdbapi.com/?t=Shrek&apikey=7771bcb0'),
        4: requests.get('https://www.omdbapi.com/?t=Conclave&apikey=7771bcb0'),
        5: requests.get('https://www.omdbapi.com/?t=Jumanji&apikey=7771bcb0'),
        6: requests.get('https://www.omdbapi.com/?t=Harry+Potter&apikey=7771bcb0'),
        7: requests.get('https://www.omdbapi.com/?t=The+Wave&apikey=7771bcb0'),
        8: requests.get('https://www.omdbapi.com/?t=The+Godfather&apikey=7771bcb0'),
        9: requests.get('https://www.omdbapi.com/?t=The+Godfather+Part+II&apikey=7771bcb0'),
        10: requests.get('https://www.omdbapi.com/?t=+The+Lord+of+the+Rings%3A+The+Return+of+the+King&apikey=7771bcb0'),
        11: requests.get('https://www.omdbapi.com/?t=+Avatar&apikey=7771bcb0')
    }
    a = response[random.randint(1, 7)].json()
    await callback.message.answer(f'Film name: {a['Title']}')
    await callback.message.answer(f'Date of release: {a['Released']}')
    await callback.message.answer_photo(a['Poster'])
    await callback.message.answer('More info on the film?', reply_markup=rec_opt)

@dp.message(F.text == 'Yes')
async def yes_rec(message: Message):
    global a
    await message.answer(a['Title'])
    await message.answer(a['Released'])
    await message.answer(a['Runtime'])
    await message.answer(a['Genre'])
    await message.answer(a['Ratings'][0]['Value'])
    await message.answer(a['Awards'])
    await message.answer('What will we do next?:', reply_markup=options)

@dp.message(F.text == 'No')
async def no_rec(message: Message):
    await message.answer('Ok', reply_markup=options)

class Film(StatesGroup):
    timee = State()
    title = State()
    seat_num = State()
    row = State()
    theatre = State()

@dp.callback_query(F.data == 'ticket')
async def ticket_buy(callback: CallbackQuery, state: FSMContext):
    await state.set_state(Film.timee)
    await callback.message.answer('When:')

@dp.message(Film.timee)
async def timee(message: Message, state: FSMContext):
    await state.update_data(timee=message.text.title())
    await state.set_state(Film.title)
    await message.answer('Film title:')

@dp.message(Film.title)
async def title(message: Message, state: FSMContext):
    await state.update_data(title=message.text.title())
    await state.set_state(Film.seat_num)
    await message.answer('What seat do you prefer(1-16)')

@dp.message(Film.seat_num)
async def seat(message: Message, state: FSMContext):
    if int(message.text) > 11:
        return await message.answer('it has to be in 1-10 group')
    if int(message.text) < 1:
        return await message.answer('it has to be in 1-10 group')
    await state.update_data(seat_num=message.text.title())
    await state.set_state(Film.row)
    await message.answer('Which row(1-10)?')

@dp.message(Film.row)
async def row(message: Message, state: FSMContext):
    if not message.text.isdigit():
        return await message.answer('Write a number')
    if int(message.text) > 17:
        return await message.answer('it has to be in 1-16 group')
    if int(message.text) < 1:
        return await message.answer('it has to be in 1-16 group')
    await state.update_data(row=message.text.title())
    await state.set_state(Film.theatre)
    await message.answer('What theatre?')

@dp.message(Film.theatre)
async def theatre(message: Message, state: FSMContext):
    await state.update_data(theatre=message.text.title())
    dataa = await state.get_data()
    data_save = f'''
                     ---{dataa['theatre']}--Ticket to {dataa['title']}---
    ---For {dataa['timee']} -- Seat: {dataa['seat_num']} in {dataa['row']} row---
    
    '''
    await message.answer(data_save)
    await state.clear()

class Issue(StatesGroup):
    issue = State()

@dp.message(Command('help'))
async def help_meh(message: Message, state: FSMContext):
    await state.set_state(Issue.issue)
    await message.answer('Write the issue')
@dp.message(Issue.issue)
async def issue(message: Message, state: FSMContext):
    await state.update_data(issue=message.text)
    an_issue = await state.get_data()
    await bot.send_message(
        chat_id=ADMIN_ID,
        text=f'Person @{message.from_user.username}\n {an_issue}'
    )
    await message.answer('message has been sent')

@dp.message()
async def everything_else(message:Message):
    await message.answer('Please use the commands below or use /help to report a issue',reply_markup=options)

async def main():
    print("Бот запущений і чекає на повідомлення...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())