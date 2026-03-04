from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from catalog import CATALOG
import cart

router = Router()

def get_main_keyboard() -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📱 Apple Devices", callback_data="catalog_list")],
        [InlineKeyboardButton(text="🛒 View Cart", callback_data="cart_view")]
    ])
    return kb

def get_catalog_keyboard() -> InlineKeyboardMarkup:
    buttons = []
    for product_id, product in CATALOG.items():
        buttons.append([InlineKeyboardButton(text=f"{product['name']} - ${product['price']}", callback_data=f"buy_{product_id}")])
    buttons.append([InlineKeyboardButton(text="🔙 Back to Main Menu", callback_data="main_menu")])
    kb = InlineKeyboardMarkup(inline_keyboard=buttons)
    return kb

def get_product_keyboard(product_id: str, product: dict) -> InlineKeyboardMarkup:
    buttons = []
    if "colors" in product:
        for i, color in enumerate(product["colors"]):
            buttons.append([InlineKeyboardButton(text=f"➕ Add {color}", callback_data=f"add_{product_id}_{i}")])
    else:
        buttons.append([InlineKeyboardButton(text="➕ Add to Cart", callback_data=f"add_{product_id}_none")])
        
    buttons.append([InlineKeyboardButton(text="🔙 Back to Catalog", callback_data="catalog_list")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_cart_keyboard() -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💳 Checkout", callback_data="checkout")],
        [InlineKeyboardButton(text="🗑️ Clear Cart", callback_data="cart_clear")],
        [InlineKeyboardButton(text="🔙 Back to Main Menu", callback_data="main_menu")]
    ])
    return kb

@router.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    text = (
        "Welcome to the Apple Store Bot! 🍏\n\n"
        "Here you can browse and buy the latest Apple products.\n"
        "Please choose an option below:"
    )
    await message.answer(text, reply_markup=get_main_keyboard())

@router.callback_query(F.data == "main_menu")
async def main_menu_handler(callback: CallbackQuery) -> None:
    text = "Please choose an option below:"
    await callback.message.edit_text(text, reply_markup=get_main_keyboard())
    await callback.answer()

@router.callback_query(F.data == "catalog_list")
async def catalog_list_handler(callback: CallbackQuery) -> None:
    text = "Select a product from our catalog:"
    await callback.message.edit_text(text, reply_markup=get_catalog_keyboard())
    await callback.answer()

@router.callback_query(F.data.startswith("buy_"))
async def product_details_handler(callback: CallbackQuery) -> None:
    product_id = callback.data.split("_")[1]
    product = CATALOG[product_id]
    
    text = (
        f"<b>{product['name']}</b>\n\n"
        f"{product['description']}\n\n"
        f"Price: ${product['price']}\n"
        f"<a href='{product['image_url']}'>&#8205;</a>"
    )
    await callback.message.edit_text(text, parse_mode="HTML", reply_markup=get_product_keyboard(product_id, product))
    await callback.answer()

@router.callback_query(F.data.startswith("add_"))
async def add_to_cart_handler(callback: CallbackQuery) -> None:
    parts = callback.data.split("_")
    product_id = parts[1]
    color_idx = parts[2]
    
    product = CATALOG[product_id]
    user_id = callback.from_user.id
    
    color = None
    if color_idx != "none":
        color = product["colors"][int(color_idx)]
        
    cart.add_to_cart(user_id, product_id, color)
    
    msg = f"{product['name']}"
    if color:
        msg += f" ({color})"
    msg += " added to your cart!"
    
    await callback.answer(msg, show_alert=True)
    
@router.callback_query(F.data == "cart_view")
async def cart_view_handler(callback: CallbackQuery) -> None:
    user_id = callback.from_user.id
    user_cart = cart.get_cart(user_id)
    
    if not user_cart:
        text = "Your cart is empty. 🛒"
        kb = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="🔙 Back", callback_data="main_menu")]])
        await callback.message.edit_text(text, reply_markup=kb)
        await callback.answer()
        return

    text = "<b>Your Cart:</b>\n\n"
    for item in user_cart:
        product = CATALOG[item["id"]]
        name = product['name']
        if item.get("color"):
            name += f" ({item['color']})"
        text += f"• {name} - ${product['price']}\n"
    
    total = cart.get_cart_total(user_id, CATALOG)
    text += f"\n<b>Total: ${total}</b>"
    
    await callback.message.edit_text(text, parse_mode="HTML", reply_markup=get_cart_keyboard())
    await callback.answer()

@router.callback_query(F.data == "cart_clear")
async def cart_clear_handler(callback: CallbackQuery) -> None:
    user_id = callback.from_user.id
    cart.clear_cart(user_id)
    text = "Your cart has been cleared. 🛒"
    kb = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="🔙 Back", callback_data="main_menu")]])
    await callback.message.edit_text(text, reply_markup=kb)
    await callback.answer("Cart cleared!")

@router.callback_query(F.data == "checkout")
async def checkout_handler(callback: CallbackQuery) -> None:
    user_id = callback.from_user.id
    user_cart = cart.get_cart(user_id)
    
    if not user_cart:
        await callback.answer("Your cart is empty!", show_alert=True)
        return
        
    total = cart.get_cart_total(user_id, CATALOG)
    cart.clear_cart(user_id)
    
    text = (
        "✅ <b>Order Placed Successfully!</b>\n\n"
        "Thank you for your purchase from the Apple Store Bot.\n"
        f"Total Paid: ${total}\n\n"
        "Your order will be processed shortly."
    )
    
    kb = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="🔙 Back to Main Menu", callback_data="main_menu")]])
    await callback.message.edit_text(text, parse_mode="HTML", reply_markup=kb)
    await callback.answer("Checkout successful!", show_alert=True)
