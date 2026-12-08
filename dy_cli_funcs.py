"""مولّد تلقائياً — مكتبة dy_cli لـ APL.

مكتبة dy_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dy_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DY_CLI_FUNCS = {
    "دي_كلي_مين_الياس_جمّع": "dy_cli.main.AliasGroup",
    "دي_كلي_مين_الياس_جمّع_جلب_كوماند": "dy_cli.main.AliasGroup.get_command",
    "دي_كلي_مين_الياس_جمّع_فورمات_هيلب": "dy_cli.main.AliasGroup.format_help",
    "دي_كلي_مين_مين": "dy_cli.main.main",
    "دي_كلي_وتيلس_إعداد_جلب": "dy_cli.utils.config.get",
    "دي_كلي_وتيلس_إعداد_جلب_كوكي_ملف": "dy_cli.utils.config.get_cookie_file",
    "دي_كلي_وتيلس_إعداد_حمّل_إعداد": "dy_cli.utils.config.load_config",
    "دي_كلي_وتيلس_إعداد_ساف_إعداد": "dy_cli.utils.config.save_config",
    "دي_كلي_وتيلس_إعداد_ضبط_قيمة": "dy_cli.utils.config.set_value",
    "دي_كلي_وتيلس_اوتبوت_برينت_اناليتيكس": "dy_cli.utils.output.print_analytics",
    "دي_كلي_وتيلس_اوتبوت_برينت_تابل": "dy_cli.utils.output.print_table",
    "دي_كلي_وتيلس_اوتبوت_برينت_تريندينج": "dy_cli.utils.output.print_trending",
    "دي_كلي_وتيلس_اوتبوت_برينت_جسون": "dy_cli.utils.output.print_json",
    "دي_كلي_وتيلس_اوتبوت_برينت_فيديو_ديتيل": "dy_cli.utils.output.print_video_detail",
    "دي_كلي_وتيلس_اوتبوت_برينت_فيديوس": "dy_cli.utils.output.print_videos",
    "دي_كلي_وتيلس_اوتبوت_برينت_كومينتس": "dy_cli.utils.output.print_comments",
    "دي_كلي_وتيلس_اوتبوت_برينت_ليف_معلومات": "dy_cli.utils.output.print_live_info",
    "دي_كلي_وتيلس_اوتبوت_برينت_وسير_بروفيل": "dy_cli.utils.output.print_user_profile",
    "دي_كلي_وتيلس_اوتبوت_خطأ": "dy_cli.utils.output.error",
    "دي_كلي_وتيلس_اوتبوت_ستاتوس": "dy_cli.utils.output.status",
    "دي_كلي_وتيلس_اوتبوت_سوكسيس": "dy_cli.utils.output.success",
    "دي_كلي_وتيلس_اوتبوت_معلومات": "dy_cli.utils.output.info",
    "دي_كلي_وتيلس_اوتبوت_وارنينج": "dy_cli.utils.output.warning",
    "دي_كلي_وتيلس_سيجناتور_أغلق_سيجن_باج": "dy_cli.utils.signature.close_sign_page",
    "دي_كلي_وتيلس_سيجناتور_بويلد_ريكويست_ورل": "dy_cli.utils.signature.build_request_url",
    "دي_كلي_وتيلس_سيجناتور_جلب_أساس_بارامس": "dy_cli.utils.signature.get_base_params",
    "دي_كلي_وتيلس_سيجناتور_جلب_سيجن_باج": "dy_cli.utils.signature.get_sign_page",
    "دي_كلي_وتيلس_سيجناتور_جلب_مس_توكين": "dy_cli.utils.signature.get_ms_token",
    "دي_كلي_وتيلس_سيجناتور_جلب_هيديرس": "dy_cli.utils.signature.get_headers",
    "دي_كلي_وتيلس_سيجناتور_جينيرات_ديفيك_يد": "dy_cli.utils.signature.generate_device_id",
    "دي_كلي_وتيلس_سيجناتور_جينيرات_يد": "dy_cli.utils.signature.generate_iid",
    "دي_كلي_وتيلس_سيجناتور_سيجن_ورل": "dy_cli.utils.signature.sign_url",
    "دي_كلي_وتيلس_سيجناتور_سيجن_ورل_اسينك": "dy_cli.utils.signature.sign_url_async",
    "دي_كلي_وتيلس_فهرس_ذاكرة_مؤقتة_جلب_حسب_فهرس": "dy_cli.utils.index_cache.get_by_index",
    "دي_كلي_وتيلس_فهرس_ذاكرة_مؤقتة_جلب_فهرس_عدد": "dy_cli.utils.index_cache.get_index_count",
    "دي_كلي_وتيلس_فهرس_ذاكرة_مؤقتة_ريسولف_يد": "dy_cli.utils.index_cache.resolve_id",
    "دي_كلي_وتيلس_فهرس_ذاكرة_مؤقتة_ساف_فهرس": "dy_cli.utils.index_cache.save_index",
    "دي_كلي_وتيلس_يكسبورت_يكسبورت_بيانات": "dy_cli.utils.export.export_data",
    "دي_كلي_وتيلس_ينفيلوب_خطأ_ينفيلوب": "dy_cli.utils.envelope.error_envelope",
    "دي_كلي_وتيلس_ينفيلوب_سوكسيس_ينفيلوب": "dy_cli.utils.envelope.success_envelope",
    "دي_كلي_وتيلس_ينفيلوب_يميت": "dy_cli.utils.envelope.emit",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_خطأ": "dy_cli.engines.api_client.DouyinAPIError",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت": "dy_cli.engines.api_client.DouyinAPIClient",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_أغلق": "dy_cli.engines.api_client.DouyinAPIClient.close",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_تريندينج": "dy_cli.engines.api_client.DouyinAPIClient.get_trending",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_دونلود_ورل": "dy_cli.engines.api_client.DouyinAPIClient.get_download_url",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_فيد": "dy_cli.engines.api_client.DouyinAPIClient.get_feed",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_فيديو_ديتيل": "dy_cli.engines.api_client.DouyinAPIClient.get_video_detail",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_كومينتس": "dy_cli.engines.api_client.DouyinAPIClient.get_comments",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_ليف_معلومات": "dy_cli.engines.api_client.DouyinAPIClient.get_live_info",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_وسير_بروفيل": "dy_cli.engines.api_client.DouyinAPIClient.get_user_profile",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_وسير_بوستس": "dy_cli.engines.api_client.DouyinAPIClient.get_user_posts",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_دونلود_ملف": "dy_cli.engines.api_client.DouyinAPIClient.download_file",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_ريسولف_شار_ورل": "dy_cli.engines.api_client.DouyinAPIClient.resolve_share_url",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_سيرتش": "dy_cli.engines.api_client.DouyinAPIClient.search",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_سيرتش_وسيرس": "dy_cli.engines.api_client.DouyinAPIClient.search_users",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_فروم_إعداد": "dy_cli.engines.api_client.DouyinAPIClient.from_config",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_خطأ": "dy_cli.engines.playwright_client.PlaywrightError",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت": "dy_cli.engines.playwright_client.PlaywrightClient",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_بوبليش_فيديو": "dy_cli.engines.playwright_client.PlaywrightClient.publish_video",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_بوبليش_يماج_نص": "dy_cli.engines.playwright_client.PlaywrightClient.publish_image_text",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_تشيك_لوجين": "dy_cli.engines.playwright_client.PlaywrightClient.check_login",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_جلب_اناليتيكس": "dy_cli.engines.playwright_client.PlaywrightClient.get_analytics",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_جلب_كومينتس": "dy_cli.engines.playwright_client.PlaywrightClient.get_comments",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_جلب_نوتيفيكاتيونس": "dy_cli.engines.playwright_client.PlaywrightClient.get_notifications",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_كوكي_يكسيستس": "dy_cli.engines.playwright_client.PlaywrightClient.cookie_exists",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_لوجاوت": "dy_cli.engines.playwright_client.PlaywrightClient.logout",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_لوجين": "dy_cli.engines.playwright_client.PlaywrightClient.login",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_ينتيراكت": "dy_cli.engines.playwright_client.PlaywrightClient.interact",
}

DY_CLI_CONSTS = {
    "دي_كلي_مين_بانير": "dy_cli.main.BANNER",
    "دي_كلي_وتيلس_إعداد_إعداد_DIR": "dy_cli.utils.config.CONFIG_DIR",
    "دي_كلي_وتيلس_إعداد_إعداد_FILE": "dy_cli.utils.config.CONFIG_FILE",
    "دي_كلي_وتيلس_إعداد_كوكيس_DIR": "dy_cli.utils.config.COOKIES_DIR",
    "دي_كلي_وتيلس_فهرس_ذاكرة_مؤقتة_INDEX_FILE": "dy_cli.utils.index_cache.INDEX_FILE",
    "دي_كلي_وتيلس_فهرس_ذاكرة_مؤقتة_إعداد_DIR": "dy_cli.utils.index_cache.CONFIG_DIR",
    "دي_كلي_وتيلس_ينفيلوب_ستشيما_فيرسيون": "dy_cli.utils.envelope.SCHEMA_VERSION",
    "دي_كلي_ينجينيس_ابي_كلينت_API_دومين": "dy_cli.engines.api_client.API_DOMAIN",
    "دي_كلي_ينجينيس_ابي_كلينت_FEED_URL": "dy_cli.engines.api_client.FEED_URL",
    "دي_كلي_ينجينيس_ابي_كلينت_LIVE_INFO_URL": "dy_cli.engines.api_client.LIVE_INFO_URL",
    "دي_كلي_ينجينيس_ابي_كلينت_TTWID_URL": "dy_cli.engines.api_client.TTWID_URL",
    "دي_كلي_ينجينيس_ابي_كلينت_USER_POSTS_URL": "dy_cli.engines.api_client.USER_POSTS_URL",
    "دي_كلي_ينجينيس_ابي_كلينت_USER_بروفيل_URL": "dy_cli.engines.api_client.USER_PROFILE_URL",
    "دي_كلي_ينجينيس_ابي_كلينت_USER_سيرتش_URL": "dy_cli.engines.api_client.USER_SEARCH_URL",
    "دي_كلي_ينجينيس_ابي_كلينت_VIDEO_ديتيل_URL": "dy_cli.engines.api_client.VIDEO_DETAIL_URL",
    "دي_كلي_ينجينيس_ابي_كلينت_VIDEO_كومينتس_URL": "dy_cli.engines.api_client.VIDEO_COMMENTS_URL",
    "دي_كلي_ينجينيس_ابي_كلينت_تريندينج_URL": "dy_cli.engines.api_client.TRENDING_URL",
    "دي_كلي_ينجينيس_ابي_كلينت_داوين_دومين": "dy_cli.engines.api_client.DOUYIN_DOMAIN",
    "دي_كلي_ينجينيس_ابي_كلينت_ريكويست_مهلة": "dy_cli.engines.api_client.REQUEST_TIMEOUT",
    "دي_كلي_ينجينيس_ابي_كلينت_سوجيست_URL": "dy_cli.engines.api_client.SUGGEST_URL",
    "دي_كلي_ينجينيس_ابي_كلينت_سيرتش_URL": "dy_cli.engines.api_client.SEARCH_URL",
    "دي_كلي_ينجينيس_ابي_كلينت_يسداوين_ديتيل_URL": "dy_cli.engines.api_client.IESDOUYIN_DETAIL_URL",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_اناليتيكس_URL": "dy_cli.engines.playwright_client.PlaywrightClient.ANALYTICS_URL",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_بوبليش_IMAGE_URL": "dy_cli.engines.playwright_client.PlaywrightClient.PUBLISH_IMAGE_URL",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_داوين_URL": "dy_cli.engines.playwright_client.PlaywrightClient.DOUYIN_URL",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_كريتور_URL": "dy_cli.engines.playwright_client.PlaywrightClient.CREATOR_URL",
    "دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_وبلود_URL": "dy_cli.engines.playwright_client.PlaywrightClient.UPLOAD_URL",
}

IMPORT_MODULES = ['dy_cli', 'dy_cli.engines.api_client', 'dy_cli.engines.playwright_client', 'dy_cli.main', 'dy_cli.utils.config', 'dy_cli.utils.envelope', 'dy_cli.utils.export', 'dy_cli.utils.index_cache', 'dy_cli.utils.output', 'dy_cli.utils.signature']
IMPORT_CHECK = r"(?<![\w.])(?:dy_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DY_CLI_HELP = [
    "# dy_cli - مكتبة dy_cli للغة APL",
]

_DY_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dy_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DY_CLI_CONSTS:
        return DY_CLI_CONSTS[word]
    if word in DY_CLI_FUNCS:
        return DY_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DY_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DY_CLI_TOKEN.sub(_dy_cli_replace, text)
