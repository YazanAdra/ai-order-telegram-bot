from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

import config
from database.db import get_orders

router = Router()


@router.message(Command("orders"))
async def cmd_orders(message: Message):
    if not message.from_user or message.from_user.id != config.ADMIN_ID:
        await message.answer("⛔ هذا الأمر مخصص لصاحب المتجر فقط.")
        return

    orders = get_orders()[:10]
    if not orders:
        await message.answer("📭 لا توجد طلبات محفوظة حالياً.")
        return

    lines = ["📋 <b>آخر الطلبات المحفوظة:</b>\n"]
    for order in orders:
        lines.append(
            f"<b>#{order['id']}</b> {order['customer_name']}\n "
            f"🛍 {order['product']} (×{order['quantity']})\n"
            f"📍 {order['address']}\n 🚚 {order['order_type']} \n"
            f"الحالة: <i>{order['status']}</i>\n"
        )

    await message.answer("\n".join(lines), parse_mode="HTML")