# مكتبة dy_cli للغة APL

مكتبة dy_cli للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dy_cli`.

## التثبيت

```
عمار مكتبة تحميل dy_cli
```

أو من داخل مشروعك:

```apl
استورد dy_cli
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dy_cli`، فلازم تكون متسطبة:

```
pip install dy-cli
```

## الكلمات اللي بتضيفها

**96 عنصراً عربياً** (الدوال: 69، الثوابت: 27).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دي_كلي_مين_الياس_جمّع` | `dy_cli.main.AliasGroup` | دالة |
| `دي_كلي_مين_الياس_جمّع_جلب_كوماند` | `dy_cli.main.AliasGroup.get_command` | دالة |
| `دي_كلي_مين_الياس_جمّع_فورمات_هيلب` | `dy_cli.main.AliasGroup.format_help` | دالة |
| `دي_كلي_مين_مين` | `dy_cli.main.main` | دالة |
| `دي_كلي_وتيلس_إعداد_جلب` | `dy_cli.utils.config.get` | دالة |
| `دي_كلي_وتيلس_إعداد_جلب_كوكي_ملف` | `dy_cli.utils.config.get_cookie_file` | دالة |
| `دي_كلي_وتيلس_إعداد_حمّل_إعداد` | `dy_cli.utils.config.load_config` | دالة |
| `دي_كلي_وتيلس_إعداد_ساف_إعداد` | `dy_cli.utils.config.save_config` | دالة |
| `دي_كلي_وتيلس_إعداد_ضبط_قيمة` | `dy_cli.utils.config.set_value` | دالة |
| `دي_كلي_وتيلس_اوتبوت_برينت_اناليتيكس` | `dy_cli.utils.output.print_analytics` | دالة |
| `دي_كلي_وتيلس_اوتبوت_برينت_تابل` | `dy_cli.utils.output.print_table` | دالة |
| `دي_كلي_وتيلس_اوتبوت_برينت_تريندينج` | `dy_cli.utils.output.print_trending` | دالة |
| `دي_كلي_وتيلس_اوتبوت_برينت_جسون` | `dy_cli.utils.output.print_json` | دالة |
| `دي_كلي_وتيلس_اوتبوت_برينت_فيديو_ديتيل` | `dy_cli.utils.output.print_video_detail` | دالة |
| `دي_كلي_وتيلس_اوتبوت_برينت_فيديوس` | `dy_cli.utils.output.print_videos` | دالة |
| `دي_كلي_وتيلس_اوتبوت_برينت_كومينتس` | `dy_cli.utils.output.print_comments` | دالة |
| `دي_كلي_وتيلس_اوتبوت_برينت_ليف_معلومات` | `dy_cli.utils.output.print_live_info` | دالة |
| `دي_كلي_وتيلس_اوتبوت_برينت_وسير_بروفيل` | `dy_cli.utils.output.print_user_profile` | دالة |
| `دي_كلي_وتيلس_اوتبوت_خطأ` | `dy_cli.utils.output.error` | دالة |
| `دي_كلي_وتيلس_اوتبوت_ستاتوس` | `dy_cli.utils.output.status` | دالة |
| `دي_كلي_وتيلس_اوتبوت_سوكسيس` | `dy_cli.utils.output.success` | دالة |
| `دي_كلي_وتيلس_اوتبوت_معلومات` | `dy_cli.utils.output.info` | دالة |
| `دي_كلي_وتيلس_اوتبوت_وارنينج` | `dy_cli.utils.output.warning` | دالة |
| `دي_كلي_وتيلس_سيجناتور_أغلق_سيجن_باج` | `dy_cli.utils.signature.close_sign_page` | دالة |
| `دي_كلي_وتيلس_سيجناتور_بويلد_ريكويست_ورل` | `dy_cli.utils.signature.build_request_url` | دالة |
| `دي_كلي_وتيلس_سيجناتور_جلب_أساس_بارامس` | `dy_cli.utils.signature.get_base_params` | دالة |
| `دي_كلي_وتيلس_سيجناتور_جلب_سيجن_باج` | `dy_cli.utils.signature.get_sign_page` | دالة |
| `دي_كلي_وتيلس_سيجناتور_جلب_مس_توكين` | `dy_cli.utils.signature.get_ms_token` | دالة |
| `دي_كلي_وتيلس_سيجناتور_جلب_هيديرس` | `dy_cli.utils.signature.get_headers` | دالة |
| `دي_كلي_وتيلس_سيجناتور_جينيرات_ديفيك_يد` | `dy_cli.utils.signature.generate_device_id` | دالة |
| `دي_كلي_وتيلس_سيجناتور_جينيرات_يد` | `dy_cli.utils.signature.generate_iid` | دالة |
| `دي_كلي_وتيلس_سيجناتور_سيجن_ورل` | `dy_cli.utils.signature.sign_url` | دالة |
| `دي_كلي_وتيلس_سيجناتور_سيجن_ورل_اسينك` | `dy_cli.utils.signature.sign_url_async` | دالة |
| `دي_كلي_وتيلس_فهرس_ذاكرة_مؤقتة_جلب_حسب_فهرس` | `dy_cli.utils.index_cache.get_by_index` | دالة |
| `دي_كلي_وتيلس_فهرس_ذاكرة_مؤقتة_جلب_فهرس_عدد` | `dy_cli.utils.index_cache.get_index_count` | دالة |
| `دي_كلي_وتيلس_فهرس_ذاكرة_مؤقتة_ريسولف_يد` | `dy_cli.utils.index_cache.resolve_id` | دالة |
| `دي_كلي_وتيلس_فهرس_ذاكرة_مؤقتة_ساف_فهرس` | `dy_cli.utils.index_cache.save_index` | دالة |
| `دي_كلي_وتيلس_يكسبورت_يكسبورت_بيانات` | `dy_cli.utils.export.export_data` | دالة |
| `دي_كلي_وتيلس_ينفيلوب_خطأ_ينفيلوب` | `dy_cli.utils.envelope.error_envelope` | دالة |
| `دي_كلي_وتيلس_ينفيلوب_سوكسيس_ينفيلوب` | `dy_cli.utils.envelope.success_envelope` | دالة |
| `دي_كلي_وتيلس_ينفيلوب_يميت` | `dy_cli.utils.envelope.emit` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_خطأ` | `dy_cli.engines.api_client.DouyinAPIError` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت` | `dy_cli.engines.api_client.DouyinAPIClient` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_أغلق` | `dy_cli.engines.api_client.DouyinAPIClient.close` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_تريندينج` | `dy_cli.engines.api_client.DouyinAPIClient.get_trending` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_دونلود_ورل` | `dy_cli.engines.api_client.DouyinAPIClient.get_download_url` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_فيد` | `dy_cli.engines.api_client.DouyinAPIClient.get_feed` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_فيديو_ديتيل` | `dy_cli.engines.api_client.DouyinAPIClient.get_video_detail` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_كومينتس` | `dy_cli.engines.api_client.DouyinAPIClient.get_comments` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_ليف_معلومات` | `dy_cli.engines.api_client.DouyinAPIClient.get_live_info` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_وسير_بروفيل` | `dy_cli.engines.api_client.DouyinAPIClient.get_user_profile` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_جلب_وسير_بوستس` | `dy_cli.engines.api_client.DouyinAPIClient.get_user_posts` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_دونلود_ملف` | `dy_cli.engines.api_client.DouyinAPIClient.download_file` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_ريسولف_شار_ورل` | `dy_cli.engines.api_client.DouyinAPIClient.resolve_share_url` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_سيرتش` | `dy_cli.engines.api_client.DouyinAPIClient.search` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_سيرتش_وسيرس` | `dy_cli.engines.api_client.DouyinAPIClient.search_users` | دالة |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_API_كلينت_فروم_إعداد` | `dy_cli.engines.api_client.DouyinAPIClient.from_config` | دالة |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_خطأ` | `dy_cli.engines.playwright_client.PlaywrightError` | دالة |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت` | `dy_cli.engines.playwright_client.PlaywrightClient` | دالة |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_بوبليش_فيديو` | `dy_cli.engines.playwright_client.PlaywrightClient.publish_video` | دالة |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_بوبليش_يماج_نص` | `dy_cli.engines.playwright_client.PlaywrightClient.publish_image_text` | دالة |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_تشيك_لوجين` | `dy_cli.engines.playwright_client.PlaywrightClient.check_login` | دالة |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_جلب_اناليتيكس` | `dy_cli.engines.playwright_client.PlaywrightClient.get_analytics` | دالة |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_جلب_كومينتس` | `dy_cli.engines.playwright_client.PlaywrightClient.get_comments` | دالة |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_جلب_نوتيفيكاتيونس` | `dy_cli.engines.playwright_client.PlaywrightClient.get_notifications` | دالة |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_كوكي_يكسيستس` | `dy_cli.engines.playwright_client.PlaywrightClient.cookie_exists` | دالة |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_لوجاوت` | `dy_cli.engines.playwright_client.PlaywrightClient.logout` | دالة |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_لوجين` | `dy_cli.engines.playwright_client.PlaywrightClient.login` | دالة |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_ينتيراكت` | `dy_cli.engines.playwright_client.PlaywrightClient.interact` | دالة |
| `دي_كلي_مين_بانير` | `dy_cli.main.BANNER` | ثابت |
| `دي_كلي_وتيلس_إعداد_إعداد_DIR` | `dy_cli.utils.config.CONFIG_DIR` | ثابت |
| `دي_كلي_وتيلس_إعداد_إعداد_FILE` | `dy_cli.utils.config.CONFIG_FILE` | ثابت |
| `دي_كلي_وتيلس_إعداد_كوكيس_DIR` | `dy_cli.utils.config.COOKIES_DIR` | ثابت |
| `دي_كلي_وتيلس_فهرس_ذاكرة_مؤقتة_INDEX_FILE` | `dy_cli.utils.index_cache.INDEX_FILE` | ثابت |
| `دي_كلي_وتيلس_فهرس_ذاكرة_مؤقتة_إعداد_DIR` | `dy_cli.utils.index_cache.CONFIG_DIR` | ثابت |
| `دي_كلي_وتيلس_ينفيلوب_ستشيما_فيرسيون` | `dy_cli.utils.envelope.SCHEMA_VERSION` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_API_دومين` | `dy_cli.engines.api_client.API_DOMAIN` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_FEED_URL` | `dy_cli.engines.api_client.FEED_URL` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_LIVE_INFO_URL` | `dy_cli.engines.api_client.LIVE_INFO_URL` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_TTWID_URL` | `dy_cli.engines.api_client.TTWID_URL` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_USER_POSTS_URL` | `dy_cli.engines.api_client.USER_POSTS_URL` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_USER_بروفيل_URL` | `dy_cli.engines.api_client.USER_PROFILE_URL` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_USER_سيرتش_URL` | `dy_cli.engines.api_client.USER_SEARCH_URL` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_VIDEO_ديتيل_URL` | `dy_cli.engines.api_client.VIDEO_DETAIL_URL` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_VIDEO_كومينتس_URL` | `dy_cli.engines.api_client.VIDEO_COMMENTS_URL` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_تريندينج_URL` | `dy_cli.engines.api_client.TRENDING_URL` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_داوين_دومين` | `dy_cli.engines.api_client.DOUYIN_DOMAIN` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_ريكويست_مهلة` | `dy_cli.engines.api_client.REQUEST_TIMEOUT` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_سوجيست_URL` | `dy_cli.engines.api_client.SUGGEST_URL` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_سيرتش_URL` | `dy_cli.engines.api_client.SEARCH_URL` | ثابت |
| `دي_كلي_ينجينيس_ابي_كلينت_يسداوين_ديتيل_URL` | `dy_cli.engines.api_client.IESDOUYIN_DETAIL_URL` | ثابت |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_اناليتيكس_URL` | `dy_cli.engines.playwright_client.PlaywrightClient.ANALYTICS_URL` | ثابت |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_بوبليش_IMAGE_URL` | `dy_cli.engines.playwright_client.PlaywrightClient.PUBLISH_IMAGE_URL` | ثابت |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_داوين_URL` | `dy_cli.engines.playwright_client.PlaywrightClient.DOUYIN_URL` | ثابت |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_كريتور_URL` | `dy_cli.engines.playwright_client.PlaywrightClient.CREATOR_URL` | ثابت |
| `دي_كلي_ينجينيس_بليوريغت_كلينت_بليوريغت_كلينت_وبلود_URL` | `dy_cli.engines.playwright_client.PlaywrightClient.UPLOAD_URL` | ثابت |
