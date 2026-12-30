from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def confirm_order_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            
                [InlineKeyboardButton(
                    text="✅ تأكيد وحفظ الطلب",
                    callback_data="confirm_order",
                )],
                [InlineKeyboardButton(
                    text="❌ إلغاء",
                    callback_data="cancel_order",
                )]
            
        ]
    )