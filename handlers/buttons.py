from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


menu_inline = InlineKeyboardMarkup(

    inline_keyboard=[
        [InlineKeyboardButton(text='ЗАДАНИЯ', callback_data='my_tasks')],
        [InlineKeyboardButton(text='МОЙ ДЕНЬ', callback_data='my_day')],
        [InlineKeyboardButton(text='ПЛАНЫ', callback_data='my_plans')]
    ]
)

my_plans_inline = InlineKeyboardMarkup(

    inline_keyboard=[
        [InlineKeyboardButton(text='➕ Добавить задание', callback_data='add_problem')],
        [InlineKeyboardButton(text='Все задания', callback_data='tasks')]

    ]

)


def task_action(id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text='Удалить', callback_data=f'delete:{id}')]
            
        ]
    )

def confirm_delete(id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text='Да, удалить',
                    callback_data=f'confirm_delete:{id}'
                ),
                InlineKeyboardButton(
                    text='Отмена',
                    callback_data=f'cancel_delete:{id}'
                )
            ]
        ]
    )

# my_day_inline = InlineKeyboardMarkup(
#     inline_keyboard=[
#         [InlineKeyboardButton(text='Сегодня', callback_data='my_day_tasks')]
#     ]
# )