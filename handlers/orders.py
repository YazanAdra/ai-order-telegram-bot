from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from aiogram.exceptions import TelegramAPIError
import config
from database.db import add_order
from keyboards.menus import confirm_order_keyboard
from services.ai_extractor import extract_order

router = Router()


@router.message(F.text & ~F.text.startswith("/"))
async def handle_order_text(message: Message, state: FSMContext):
    status_msg = await message.answer("⏳ جاري تحليل الطلب بالذكاء الاصطناعي...")

    order = await extract_order(message.text)
    if order is None:
        await status_msg.edit_text(
            "⚠️ ما قدرت أستخرج كل تفاصيل الطلب.\n"
            "تأكد من ذكر: الاسم، المنتج، الكمية، والعنوان."
        )
        return

    await state.update_data(pending_order=order.model_dump())

    summary = (
        "📦 <b>ملخص الطلب المستخرج:</b>\n\n"
        f"👤 الاسم: {order.customer_name}\n"
        f"🛍 المنتج: {order.product}\n"
        f"🔢 الكمية: {order.quantity}\n"
        f"📍 العنوان: {order.address}\n"
        f"🚚 النوع: {order.order_type}\n\n"
        "هل البيانات صحيحة؟"
    )
    await status_msg.edit_text(
        summary,
        parse_mode="HTML",
        reply_markup=confirm_order_keyboard(),
    )


@router.callback_query(F.data == "confirm_order")
async def confirm_order(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    pending_order = data.get("pending_order")

    if not pending_order:
        await callback.message.edit_text("⚠️ انتهت صلاحية هذا الطلب، أرسله من جديد.")
        await callback.answer()
        return

    order_id = add_order(**pending_order)
    await state.clear()

    sender = callback.from_user
    sender_label = f"@{sender.username}" if sender.username else sender.full_name
    channel_text = (
        f"🆕 <b>طلب جديد مؤكد #{order_id}</b>\n\n"
        f"👤 الاسم: {pending_order['customer_name']}\n"
        f"🛍 المنتج: {pending_order['product']}\n"
        f"🔢 الكمية: {pending_order['quantity']}\n"
        f"📍 العنوان: {pending_order['address']}\n"
        f"🚚 النوع: {pending_order['order_type']}\n"
        f"📩 بواسطة: {sender_label}"
    )

    try:
        await callback.bot.send_message(
            chat_id=config.ORDERS_CHAT_ID,
            text=channel_text,
            parse_mode="HTML",
        )
    except TelegramAPIError as e:
        print("Channel notification failed:", e)
        
    await callback.message.edit_text(
        f"✅ تم تأكيد وحفظ الطلب بنجاح!\n"
        f"رقم الطلب: <b>#{order_id}</b>",
        parse_mode="HTML",
    )
    await callback.answer("تم الحفظ!")


@router.callback_query(F.data == "cancel_order")
async def cancel_order(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.edit_text("❌ تم إلغاء الطلب.")
    await callback.answer("تم الإلغاء")