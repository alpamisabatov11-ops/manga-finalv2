"""
en.py — English language texts
"""

# ==============================
# START / GENERAL
# ==============================

WELCOME = """👋 Welcome, <b>{name}</b>!

📚 Here you can read the best <b>manga</b> and watch <b>anime</b> in your language.

Choose an option below 👇"""

WELCOME_BACK = """👋 Welcome back, <b>{name}</b>!

Choose an option below 👇"""

CHOOSE_LANGUAGE = """🌐 Choose your language / Tilni tanlang / Выберите язык:"""

LANGUAGE_CHANGED = """✅ Language changed!

The bot will now communicate with you in <b>English</b> 🇬🇧"""

BLOCKED = """⛔ You have been blocked from the bot.

To appeal: @MangaAdmin_username"""

SUBSCRIPTION_REQUIRED = """📢 Please subscribe to the following channels to use the bot:"""
SUBSCRIPTION_CHECK = """⏳ Checking..."""
SUBSCRIPTION_SUCCESS = """✅ Thank you! You have subscribed to all channels.\n\nWelcome to the bot! 🎉"""
SUBSCRIPTION_FAILED = """❌ You haven't subscribed to all channels yet.\n\nPlease subscribe and check again."""

MAIN_MENU = """🏠 Main menu\n\nWhat would you like to do?"""

BTN_MANGA = "📚 Manga"
BTN_ANIME = "🎌 Anime"
BTN_TOP = "🔥 TOP"
BTN_ONGOING = "⏳ Ongoing"
BTN_CONTINUE = "🔄 Continue"
BTN_SEARCH = "🔍 Search"
BTN_FAVORITES = "❤️ Favorites"
BTN_HISTORY = "📖 History"
BTN_NOTIFICATIONS = "🔔 Notifications"
BTN_PROFILE = "👤 Profile"
BTN_LANGUAGE = "🌐 Language"
BTN_PREMIUM = "💎 Premium"
BTN_SKIP = "⏭ Skip"
BTN_BACK = "🔙 Back"
BTN_MAIN_MENU = "🏠 Main menu"
BTN_FEEDBACK = "📩 Report a problem"
BTN_CANCEL = "❌ Cancel"
BTN_CONFIRM = "✅ Confirm"
BTN_YES = "✅ Yes"
BTN_NO = "❌ No"
BTN_PREV = "◀️ Previous"
BTN_NEXT = "Next ▶️"
BTN_CLOSE = "🚫 Close"

MANGA_LIST = """📚 <b>All Manga</b> ({total} total)\n\nPage: {page}/{total_pages}"""
MANGA_LIST_EMPTY = """📚 No manga yet.\n\nComing soon! 🔜"""
MANGA_DETAIL = """📖 <b>{title}</b>\n\n{cover}📝 <b>Description:</b> {description}\n🎭 <b>Genre:</b> {genres}\n📊 <b>Status:</b> {status}\n⭐ <b>Rating:</b> {rating}/5 ({rating_count} ratings)\n📚 <b>Chapters:</b> {chapters_count}\n👁 <b>Views:</b> {views}\n🕐 <b>Updated:</b> {updated_at}"""
MANGA_CHAPTERS = """📑 <b>{title}</b> — Chapter list\n\nPage: {page}/{total_pages} | Total: {total} chapters"""
MANGA_CHAPTERS_EMPTY = """📑 No chapters yet.\n\nCheck back soon! 🔜"""
MANGA_FAVORITE_ADDED = "❤️ Added to favorites!"
MANGA_FAVORITE_REMOVED = "💔 Removed from favorites!"
MANGA_WATCH_ADDED = "🔔 You will receive notifications for new chapters!"
MANGA_WATCH_REMOVED = "🔕 Notifications disabled!"

CHAPTER_SENT = """📖 <b>{manga_title}</b>\n📄 Chapter {number}\n❤️ Likes: {likes}"""
NO_PREV_CHAPTER = "◀️ This is the first chapter!"
NO_NEXT_CHAPTER = "▶️ No new chapters yet!"
ENTER_CHAPTER_NUMBER = "Enter chapter number (1 — {max}):"
CHAPTER_NUMBER_INVALID = "❌ Invalid number. Enter a number between 1 and {max}."

ANIME_LIST = """🎌 <b>All Anime</b> ({total} total)\n\nPage: {page}/{total_pages}"""
ANIME_LIST_EMPTY = """🎌 No anime yet.\n\nComing soon! 🔜"""
ANIME_DETAIL = """🎌 <b>{title}</b>\n\n{cover}📝 <b>Description:</b> {description}\n🎭 <b>Genre:</b> {genres}\n📊 <b>Status:</b> {status}\n⭐ <b>Rating:</b> {rating}/5 ({rating_count} ratings)\n🎬 <b>Episodes:</b> {episodes_count}\n👁 <b>Views:</b> {views}\n🕐 <b>Updated:</b> {updated_at}"""
ANIME_EPISODES_EMPTY = "🎬 No episodes yet."
ANIME_FAVORITE_ADDED = "❤️ Added to favorites!"
ANIME_FAVORITE_REMOVED = "💔 Removed from favorites!"
ANIME_WATCH_ADDED = "🔔 You will receive notifications for new episodes!"
ANIME_WATCH_REMOVED = "🔕 Notifications disabled!"

EPISODE_SENT = """🎬 <b>{anime_title}</b>\n📺 Episode {number}\n❤️ Likes: {likes}"""
NO_PREV_EPISODE = "◀️ This is the first episode!"
NO_NEXT_EPISODE = "▶️ No new episodes yet!"

SEARCH_START = """🔍 <b>Search</b>\n\nEnter the manga or anime title (minimum {min} characters):"""
SEARCH_RESULTS = """🔍 <b>Search: "{query}"</b>\n\nFound: {total} results"""
SEARCH_EMPTY = """🔍 Nothing found for "<b>{query}</b>".\n\nTry different keywords."""
SEARCH_TOO_SHORT = """⚠️ Query is too short.\n\nEnter at least {min} characters."""

FAVORITES_EMPTY = """❤️ <b>Favorites</b>\n\nYou haven't added anything to favorites yet.\n\nBrowse manga and anime and add them! 📚"""
FAVORITES_LIST = """❤️ <b>Favorites</b> ({total} total)\n\nPage: {page}/{total_pages}"""

HISTORY_EMPTY = """📖 <b>History</b>\n\nYou haven't read anything yet.\n\nStart reading manga or watching anime! 📚"""
HISTORY_LIST = """📖 <b>History</b> ({total} total)\n\nPage: {page}/{total_pages}"""

PROFILE = """👤 <b>My Profile</b>\n\n🆔 ID: <code>{user_id}</code>\n👤 Name: {name}\n🌐 Language: {language}\n💎 Premium: {premium_status}\n📅 Registered: {created_at}\n\n📊 <b>Statistics:</b>\n📚 Manga read: {manga_count}\n🎌 Anime watched: {anime_count}\n⭐ Ratings given: {ratings_count}"""
PREMIUM_STATUS_ACTIVE = "✅ Active until {date} ({days} days left)"
PREMIUM_STATUS_INACTIVE = "❌ Not active"

PREMIUM_INFO = """💎 <b>Premium Subscription</b>\n\n🚀 Premium benefits:\n• New chapters <b>{hours} hours</b> before everyone else\n• Access to all premium content\n• No mandatory subscriptions\n\n💰 <b>Prices:</b>\n• 1 month — {price_1m} UZS\n• 3 months — {price_3m} UZS\n• 1 year — {price_1y} UZS"""
PREMIUM_ACTIVE_INFO = """💎 <b>Your Premium is Active!</b>\n\n📅 Start: {start_date}\n⏰ Expires: {end_date}\n⏳ Days remaining: {days}"""
PREMIUM_CHOOSE_PLAN = "💎 Choose a subscription plan:"
PREMIUM_CHOOSE_PAYMENT = "💳 Choose a payment method:"
PREMIUM_PAYMENT_STARS = """⭐ <b>Payment via Telegram Stars</b>\n\nAmount: <b>{amount} Stars</b>\n\nClick the button below to pay:"""
PREMIUM_MANUAL_INSTRUCTIONS = """💳 <b>Manual Payment</b>\n\nAmount: <b>{amount} UZS</b>\nCard: <code>{card}</code>\n\nAfter payment, send a screenshot with the comment:\n<code>{comment}</code>"""
PREMIUM_ACTIVATED = """🎉 Congratulations! Your Premium has been activated!\n\nExpires: {date}"""
PREMIUM_ALREADY_ACTIVE = "💎 You already have an active Premium!"
PREMIUM_EXTENDED = "✅ Premium extended! New expiry: {date}"
PREMIUM_PROMO_ENTER = "🎁 Enter your promo code:"
PREMIUM_PROMO_SUCCESS = "🎉 Promo code applied! +{days} days of Premium"
PREMIUM_PROMO_INVALID = "❌ Invalid or expired promo code."
PREMIUM_PROMO_USED = "❌ You have already used this promo code."

REFERRAL_INFO = """👥 <b>Referral Program</b>\n\n🔗 Your link:\n{link}\n\n👥 Friends invited: {count}\n🎁 Bonus: {bonus} days of Premium per person\n\nShare the link and get Premium for free!"""

NOTIFICATIONS_EMPTY = "🔔 No new notifications."
NOTIFICATIONS_LIST = "🔔 <b>Notifications</b> ({total} total)\n\nPage: {page}/{total_pages}"

TOP_LIST = "🔥 <b>TOP {type}</b>\n\nPage: {page}/{total_pages}"
ONGOING_LIST = "⏳ <b>Ongoing {type}</b> ({total} total)\n\nPage: {page}/{total_pages}"
ONGOING_EMPTY = "⏳ No ongoing content yet."
RANDOM_RESULT = "🎲 Random selection for you!"

COMMENTS_LIST = "💬 <b>Comments</b> ({total} total)\n\nPage: {page}/{total_pages}"
COMMENTS_EMPTY = "💬 No comments yet. Be the first!"
COMMENT_ADD_PROMPT = "✏️ Write your comment ({min}–{max} characters):"
COMMENT_TOO_SHORT = "❌ Comment is too short. Minimum {min} characters."
COMMENT_TOO_LONG = "❌ Comment is too long. Maximum {max} characters."
COMMENT_ADDED = "✅ Comment added!"
COMMENT_DELETED = "🗑 Comment deleted."

RATE_TITLE = "⭐ Rate <b>{title}</b>:"
RATE_SUCCESS = "✅ Thank you! You rated it {score}/5 ⭐"

MAINTENANCE_USER_MSG = "🔧 The bot is under maintenance. Please try again later."

ERROR_NOT_FOUND = "❌ Not found."
ERROR_PERMISSION_DENIED = "⛔ You don't have permission!"
ERROR_PREMIUM_REQUIRED = "💎 This content is for Premium subscribers only!\n\nGet Premium to access all content."
CONTENT_NOT_AVAILABLE_YET = "⏳ This content will be available in {hours} hours.\n\nGet Premium to access it right now!"

BTN_READ = "📖 Read"
BTN_CHAPTERS = "📑 Chapters"
BTN_RATE = "⭐ Rate"
BTN_FAVORITE = "❤️ Add to favorites"
BTN_UNFAVORITE = "💔 Remove from favorites"
BTN_WATCH = "🔔 Subscribe"
BTN_UNWATCH = "🔕 Unsubscribe"
BTN_COMMENTS = "💬 Comments ({count})"
BTN_LIKE = "❤️ {count}"
BTN_DISLIKE = "👎"
BTN_PREV_CHAPTER = "◀️"
BTN_NEXT_CHAPTER = "▶️"
BTN_BACK_TO_MANGA = "🔙 Back to manga"
BTN_BACK_TO_ANIME = "🔙 Back to anime"
BTN_SEARCH_AGAIN = "🔍 Search again"
BTN_GET_PREMIUM = "💎 Get Premium"
BTN_ENTER_PROMO = "🎁 Enter promo code"
BTN_PREMIUM_1M = "1️⃣ 1 month — {price} UZS"
BTN_PREMIUM_3M = "3️⃣ 3 months — {price} UZS"
BTN_PREMIUM_1Y = "1️⃣2️⃣ 1 year — {price} UZS"
BTN_PREMIUM_EXTEND = "🔄 Extend"
BTN_PAY_STARS = "⭐ Pay with Stars ({amount}★)"
BTN_PAY_CLICK = "💳 Pay via Click"
BTN_PAY_PAYME = "💳 Pay via Payme"
BTN_PAY_MANUAL = "💵 Manual payment"
BTN_CHECK_PAYMENT = "✅ I've paid"
BTN_REFERRAL_LINK = "🔗 My referral link"
BTN_POST_NOW = "📢 Post now"
BTN_POST_NO = "⏭ Skip"
BTN_18PLUS_YES = "🔞 Yes, 18+"
BTN_18PLUS_NO = "✅ No, all ages"
BTN_PREMIUM_YES = "✅ Yes, premium"
BTN_PREMIUM_NO = "❌ No, free"

# ==============================
# ADMIN PANEL
# ==============================

ADMIN_WELCOME = """👑 <b>Admin Panel</b>

Level: <b>{level}</b>
Admin: <b>{name}</b>
Date: {date} {time}

📊 <b>Statistics:</b>
👥 Total users: <b>{total_users}</b>
💎 Premium users: <b>{premium_users}</b>
📚 Manga: <b>{manga_count}</b>
🎌 Anime: <b>{anime_count}</b>
🆕 New today: <b>{today_users}</b>"""

USERS_MENU = """👥 <b>User Management</b>\n\nTotal: <b>{total}</b>\nPremium: <b>{premium}</b>\nBlocked: <b>{blocked}</b>"""
USER_NOT_FOUND = "❌ User not found."
USER_INFO = """👤 <b>User Info</b>\n\n🆔 ID: <code>{user_id}</code>\n👤 Name: {name}\n🔗 Username: {username}\n🌐 Language: {language}\n💎 Premium: {premium}\n📅 Registered: {created_at}\n⚠️ Warnings: {warns}/{max_warns}\n🚫 Blocked: {is_blocked}"""
USER_PREMIUM_GIVEN = "✅ Premium granted to {name} for {days} days!"
USER_PREMIUM_REMOVED = "❌ Premium removed from {name}!"
USER_WARNED = "⚠️ {name} has been warned ({warns}/{max_warns})!"
USER_BLOCKED = "🚫 {name} has been blocked!"
USER_UNBLOCKED = "✅ {name} has been unblocked!"
BROADCAST_MENU = "📢 <b>Broadcast</b>\n\nTotal users: {total}\nPremium: {premium}\nActive today: {today}"
BROADCAST_SENT = "✅ Message sent to {count} users!"
BROADCAST_CONFIRM = "📢 Send to <b>{count}</b> users?\n\nMessage:\n{text}"

ADD_MANGA_TITLE = "📖 Enter manga title:"
ADD_MANGA_DESC = "📝 Enter manga description:"
ADD_MANGA_GENRES = "🎭 Select genres (you can choose multiple):\n\nSelected: {selected}"
ADD_MANGA_STATUS = "📊 Select status:"
ADD_MANGA_PREMIUM = "💎 Is this premium content?"
ADD_MANGA_18PLUS = "🔞 Is this 18+ content?"
ADD_MANGA_COVER = "🖼 Send cover image or skip:"
ADD_MANGA_SUCCESS = "✅ Manga <b>{title}</b> successfully added!"
ADD_CHAPTER_MANGA = "📖 Enter manga title to add a chapter to:"
ADD_CHAPTER_NUMBER = "📄 Enter chapter number:"
ADD_CHAPTER_TITLE = "📝 Enter chapter title (or skip):"
ADD_CHAPTER_FILE = "📎 Send the chapter file (PDF):"
ADD_CHAPTER_SUCCESS = "✅ Chapter {number} successfully added!"
ADD_ANIME_TITLE = "🎌 Enter anime title:"
ADD_ANIME_DESC = "📝 Enter anime description:"
ADD_ANIME_GENRES = "🎭 Select genres:\n\nSelected: {selected}"
ADD_EPISODE_ANIME = "🎬 Enter anime title to add an episode to:"
ADD_EPISODE_NUMBER = "📺 Enter episode number:"
ADD_EPISODE_TITLE = "📝 Enter episode title (or skip):"
ADD_EPISODE_FILE = "🎬 Send the episode file (video):"
ADD_EPISODE_SUCCESS = "✅ Episode {number} successfully added!"
ADD_GENRE_CUSTOM_PROMPT = "✏️ Enter the genre name:"
ADD_GENRE_CUSTOM_SUCCESS = "✅ Genre «{genre}» added!"

BTN_ADMIN_CONTENT = "📚 Content"
BTN_ADMIN_USERS = "👥 Users"
BTN_ADMIN_PREMIUM = "💎 Premium"
BTN_ADMIN_BROADCAST = "📢 Broadcast"
BTN_ADMIN_STATS = "📊 Statistics"
BTN_ADMIN_CHANNELS = "📢 Channels"
BTN_ADMIN_SETTINGS = "⚙️ Settings"
BTN_ADMIN_BACKUP = "💾 Backup"
BTN_ADMIN_LOGS = "📋 Logs"
BTN_ADMIN_ADMINS = "👑 Admins"
BTN_ADMIN_MANGA = "📚 Manga"
BTN_ADMIN_ANIME = "🎌 Anime"
BTN_ADD_MANGA = "➕ Add new manga"
BTN_EDIT_MANGA = "📝 Edit manga"
BTN_DELETE_MANGA = "🗑 Delete manga"
BTN_ADD_CHAPTER = "📄 Add chapter"
BTN_EDIT_CHAPTER = "📝 Edit chapter"
BTN_DELETE_CHAPTER = "🗑 Delete chapter"
BTN_ALL_MANGA_LIST = "📋 All manga"
BTN_ADD_ANIME = "➕ Add new anime"
BTN_ADD_EPISODE = "🎬 Add episode"
BTN_DELETE_ANIME = "🗑 Delete anime"
BTN_DELETE_EPISODE = "🗑 Delete episode"
BTN_ALL_ANIME_LIST = "📋 All anime"
BTN_ALL_USERS = "📋 All users"
BTN_PREMIUM_USERS = "💎 Premium users"
BTN_BLOCKED_USERS = "🚫 Blocked"
BTN_NEW_TODAY = "🆕 New today"
BTN_SEARCH_USER = "🔍 Find user"
BTN_ADD_CUSTOM_GENRE = "✏️ Add custom genre"

COMMAND_START = "Start the bot"
COMMAND_HELP = "Help and guide"
COMMAND_PREMIUM = "Premium info"
COMMAND_REF = "My referral link"
COMMAND_SEARCH = "Search manga or anime"
COMMAND_CONTINUE = "Continue from last"
COMMAND_FAVORITES = "Favorites list"
COMMAND_HISTORY = "Reading history"
COMMAND_PROFILE = "My profile"
COMMAND_LANGUAGE = "Change language"
COMMAND_TOP = "TOP manga and anime"
COMMAND_RANDOM = "Random manga or anime"
COMMAND_NEW = "Newly added content"
COMMAND_ONGOING = "Ongoing content"
COMMAND_GENRES = "Filter by genre"
COMMAND_SETTINGS = "Settings"
COMMAND_ADMIN = "Admin panel"
COMMAND_STATS = "Statistics"
COMMAND_BROADCAST = "Send broadcast"
COMMAND_BACKUP = "Create backup"
COMMAND_LOGS = "View logs"

# ==============================
# FEEDBACK
# ==============================

FEEDBACK_PROMPT = """📩 <b>Report a Problem</b>

What's not working? Please describe in detail:

<b>Example:</b>
Manga: One Piece, chapter 3 — file won't load

Or write the anime name, episode number and the issue:"""

FEEDBACK_SENT = """✅ Your report has been sent to the admin!

They'll look into it soon."""
