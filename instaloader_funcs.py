"""مولّد تلقائياً — مكتبة instaloader لـ APL.

إنستجرام.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية instaloader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INSTALOADER_FUNCS = {
    "إنستالودر_ستروكتوريس_بروفيل": "instaloader.structures.Profile",
    "إنستالودر_ستروكتوريس_بروفيل_جلب_بروفيل_بيك_ورل": "instaloader.structures.Profile.get_profile_pic_url",
    "إنستالودر_ستروكتوريس_بروفيل_جلب_بوستس": "instaloader.structures.Profile.get_posts",
    "إنستالودر_ستروكتوريس_بروفيل_جلب_تاجيد_بوستس": "instaloader.structures.Profile.get_tagged_posts",
    "إنستالودر_ستروكتوريس_بروفيل_جلب_ريلس": "instaloader.structures.Profile.get_reels",
    "إنستالودر_ستروكتوريس_بروفيل_جلب_سافيد_بوستس": "instaloader.structures.Profile.get_saved_posts",
    "إنستالودر_ستروكتوريس_بروفيل_جلب_سيميلار_اكاونتس": "instaloader.structures.Profile.get_similar_accounts",
    "إنستالودر_ستروكتوريس_بروفيل_جلب_فولويد_هاشتاجس": "instaloader.structures.Profile.get_followed_hashtags",
    "إنستالودر_ستروكتوريس_بروفيل_جلب_فولويرس": "instaloader.structures.Profile.get_followers",
    "إنستالودر_ستروكتوريس_بروفيل_جلب_فولويس": "instaloader.structures.Profile.get_followees",
    "إنستالودر_ستروكتوريس_بروفيل_جلب_يجتف_بوستس": "instaloader.structures.Profile.get_igtv_posts",
    "إنستالودر_ستروكتوريس_بروفيل_فروم_وسيرنام": "instaloader.structures.Profile.from_username",
    "إنستالودر_ستروكتوريس_بروفيل_فروم_يد": "instaloader.structures.Profile.from_id",
    "إنستالودر_ستروكتوريس_بروفيل_فروم_يفون_ستروكت": "instaloader.structures.Profile.from_iphone_struct",
    "إنستالودر_ستروكتوريس_بروفيل_ون_بروفيل": "instaloader.structures.Profile.own_profile",
    "إنستالودر_ستروكتوريس_بوست": "instaloader.structures.Post",
    "إنستالودر_ستروكتوريس_بوست_جلب_سيديكار_نوديس": "instaloader.structures.Post.get_sidecar_nodes",
    "إنستالودر_ستروكتوريس_بوست_جلب_كومينتس": "instaloader.structures.Post.get_comments",
    "إنستالودر_ستروكتوريس_بوست_جلب_ليكيس": "instaloader.structures.Post.get_likes",
    "إنستالودر_ستروكتوريس_بوست_جلب_هل_فيديوس": "instaloader.structures.Post.get_is_videos",
    "إنستالودر_ستروكتوريس_بوست_سوبورتيد_جرافقل_أنواع": "instaloader.structures.Post.supported_graphql_types",
    "إنستالودر_ستروكتوريس_بوست_سيديكار_نود": "instaloader.structures.PostSidecarNode",
    "إنستالودر_ستروكتوريس_بوست_شورتكود_إلى_ميديد": "instaloader.structures.Post.shortcode_to_mediaid",
    "إنستالودر_ستروكتوريس_بوست_فروم_شورتكود": "instaloader.structures.Post.from_shortcode",
    "إنستالودر_ستروكتوريس_بوست_فروم_ميديد": "instaloader.structures.Post.from_mediaid",
    "إنستالودر_ستروكتوريس_بوست_فروم_يفون_ستروكت": "instaloader.structures.Post.from_iphone_struct",
    "إنستالودر_ستروكتوريس_بوست_كومينت": "instaloader.structures.PostComment",
    "إنستالودر_ستروكتوريس_بوست_كومينت_انسوير": "instaloader.structures.PostCommentAnswer",
    "إنستالودر_ستروكتوريس_بوست_كومينت_فروم_يفون_ستروكت": "instaloader.structures.PostComment.from_iphone_struct",
    "إنستالودر_ستروكتوريس_بوست_لوكاتيون": "instaloader.structures.PostLocation",
    "إنستالودر_ستروكتوريس_بوست_ميديد_إلى_شورتكود": "instaloader.structures.Post.mediaid_to_shortcode",
    "إنستالودر_ستروكتوريس_توب_سيرتش_ريسولتس": "instaloader.structures.TopSearchResults",
    "إنستالودر_ستروكتوريس_توب_سيرتش_ريسولتس_جلب_بروفيليس": "instaloader.structures.TopSearchResults.get_profiles",
    "إنستالودر_ستروكتوريس_توب_سيرتش_ريسولتس_جلب_بريفيكسيد_وسيرناميس": "instaloader.structures.TopSearchResults.get_prefixed_usernames",
    "إنستالودر_ستروكتوريس_توب_سيرتش_ريسولتس_جلب_لوكاتيونس": "instaloader.structures.TopSearchResults.get_locations",
    "إنستالودر_ستروكتوريس_توب_سيرتش_ريسولتس_جلب_هاشتاج_سترينجس": "instaloader.structures.TopSearchResults.get_hashtag_strings",
    "إنستالودر_ستروكتوريس_توب_سيرتش_ريسولتس_جلب_هاشتاجس": "instaloader.structures.TopSearchResults.get_hashtags",
    "إنستالودر_ستروكتوريس_تيتل_بيك": "instaloader.structures.TitlePic",
    "إنستالودر_ستروكتوريس_جلب_جسون_ستروكتور": "instaloader.structures.get_json_structure",
    "إنستالودر_ستروكتوريس_حمّل_ستروكتور": "instaloader.structures.load_structure",
    "إنستالودر_ستروكتوريس_حمّل_ستروكتور_فروم_ملف": "instaloader.structures.load_structure_from_file",
    "إنستالودر_ستروكتوريس_ساف_ستروكتور_إلى_ملف": "instaloader.structures.save_structure_to_file",
    "إنستالودر_ستروكتوريس_ستوري": "instaloader.structures.Story",
    "إنستالودر_ستروكتوريس_ستوري_جلب_عناصر": "instaloader.structures.Story.get_items",
    "إنستالودر_ستروكتوريس_ستوري_عنصر": "instaloader.structures.StoryItem",
    "إنستالودر_ستروكتوريس_ستوري_عنصر_فروم_ميديد": "instaloader.structures.StoryItem.from_mediaid",
    "إنستالودر_ستروكتوريس_هاشتاج": "instaloader.structures.Hashtag",
    "إنستالودر_ستروكتوريس_هاشتاج_جلب_بوستس": "instaloader.structures.Hashtag.get_posts",
    "إنستالودر_ستروكتوريس_هاشتاج_جلب_بوستس_ريسومابل": "instaloader.structures.Hashtag.get_posts_resumable",
    "إنستالودر_ستروكتوريس_هاشتاج_جلب_توب_بوستس": "instaloader.structures.Hashtag.get_top_posts",
    "إنستالودر_ستروكتوريس_هاشتاج_جلب_كل_بوستس": "instaloader.structures.Hashtag.get_all_posts",
    "إنستالودر_ستروكتوريس_هاشتاج_فروم_اسم": "instaloader.structures.Hashtag.from_name",
    "إنستالودر_ستروكتوريس_هيغليغت": "instaloader.structures.Highlight",
    "إنستالودر_ستروكتوريس_هيغليغت_جلب_عناصر": "instaloader.structures.Highlight.get_items",
    "إنستالودر_سيكتيونيتيراتور_سيكتيون_مكرر": "instaloader.sectioniterator.SectionIterator",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس": "instaloader.lateststamps.LatestStamps",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_جلب_آخر_بوست_تيميستامب": "instaloader.lateststamps.LatestStamps.get_last_post_timestamp",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_جلب_آخر_تاجيد_تيميستامب": "instaloader.lateststamps.LatestStamps.get_last_tagged_timestamp",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_جلب_آخر_ريلس_تيميستامب": "instaloader.lateststamps.LatestStamps.get_last_reels_timestamp",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_جلب_آخر_ستوري_تيميستامب": "instaloader.lateststamps.LatestStamps.get_last_story_timestamp",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_جلب_آخر_يجتف_تيميستامب": "instaloader.lateststamps.LatestStamps.get_last_igtv_timestamp",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_جلب_بروفيل_بيك": "instaloader.lateststamps.LatestStamps.get_profile_pic",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_جلب_بروفيل_يد": "instaloader.lateststamps.LatestStamps.get_profile_id",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_رينام_بروفيل": "instaloader.lateststamps.LatestStamps.rename_profile",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_ساف_بروفيل_يد": "instaloader.lateststamps.LatestStamps.save_profile_id",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_ضبط_آخر_بوست_تيميستامب": "instaloader.lateststamps.LatestStamps.set_last_post_timestamp",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_ضبط_آخر_تاجيد_تيميستامب": "instaloader.lateststamps.LatestStamps.set_last_tagged_timestamp",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_ضبط_آخر_ريلس_تيميستامب": "instaloader.lateststamps.LatestStamps.set_last_reels_timestamp",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_ضبط_آخر_ستوري_تيميستامب": "instaloader.lateststamps.LatestStamps.set_last_story_timestamp",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_ضبط_آخر_يجتف_تيميستامب": "instaloader.lateststamps.LatestStamps.set_last_igtv_timestamp",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_ضبط_بروفيل_بيك": "instaloader.lateststamps.LatestStamps.set_profile_pic",
    "إنستالودر_نوديتيراتور_ريسومابل_يتيراتيون": "instaloader.nodeiterator.resumable_iteration",
    "إنستالودر_نوديتيراتور_فروزين_نود_مكرر": "instaloader.nodeiterator.FrozenNodeIterator",
    "إنستالودر_نوديتيراتور_نود_مكرر": "instaloader.nodeiterator.NodeIterator",
    "إنستالودر_نوديتيراتور_نود_مكرر_باج_طول": "instaloader.nodeiterator.NodeIterator.page_length",
    "إنستالودر_نوديتيراتور_نود_مكرر_ثاو": "instaloader.nodeiterator.NodeIterator.thaw",
    "إنستالودر_نوديتيراتور_نود_مكرر_فريز": "instaloader.nodeiterator.NodeIterator.freeze",
    "إنستالودر_يكسيبتيونس_I_فون_سوبورت_ديسابليد_استثناء": "instaloader.exceptions.IPhoneSupportDisabledException",
    "إنستالودر_يكسيبتيونس_ابورت_دونلود_استثناء": "instaloader.exceptions.AbortDownloadException",
    "إنستالودر_يكسيبتيونس_باد_ريسبونس_استثناء": "instaloader.exceptions.BadResponseException",
    "إنستالودر_يكسيبتيونس_باد_كريدينتيالس_استثناء": "instaloader.exceptions.BadCredentialsException",
    "إنستالودر_يكسيبتيونس_بروفيل_نوت_يكسيستس_استثناء": "instaloader.exceptions.ProfileNotExistsException",
    "إنستالودر_يكسيبتيونس_بروفيل_يملك_نو_بيكس_استثناء": "instaloader.exceptions.ProfileHasNoPicsException",
    "إنستالودر_يكسيبتيونس_بريفات_بروفيل_نوت_فولويد_استثناء": "instaloader.exceptions.PrivateProfileNotFollowedException",
    "إنستالودر_يكسيبتيونس_بوست_تشانجيد_استثناء": "instaloader.exceptions.PostChangedException",
    "إنستالودر_يكسيبتيونس_تو_عامل_اوث_ريكويريد_استثناء": "instaloader.exceptions.TwoFactorAuthRequiredException",
    "إنستالودر_يكسيبتيونس_تو_كثير_ريكويستس_استثناء": "instaloader.exceptions.TooManyRequestsException",
    "إنستالودر_يكسيبتيونس_كونيكتيون_استثناء": "instaloader.exceptions.ConnectionException",
    "إنستالودر_يكسيبتيونس_كويري_ريتورنيد_باد_ريكويست_استثناء": "instaloader.exceptions.QueryReturnedBadRequestException",
    "إنستالودر_يكسيبتيونس_كويري_ريتورنيد_فوربيدين_استثناء": "instaloader.exceptions.QueryReturnedForbiddenException",
    "إنستالودر_يكسيبتيونس_كويري_ريتورنيد_نوت_فاوند_استثناء": "instaloader.exceptions.QueryReturnedNotFoundException",
    "إنستالودر_يكسيبتيونس_لوجين_استثناء": "instaloader.exceptions.LoginException",
    "إنستالودر_يكسيبتيونس_لوجين_ريكويريد_استثناء": "instaloader.exceptions.LoginRequiredException",
    "إنستالودر_يكسيبتيونس_ينستالودير_استثناء": "instaloader.exceptions.InstaloaderException",
    "إنستالودر_يكسيبتيونس_ينفاليد_ارجومينت_استثناء": "instaloader.exceptions.InvalidArgumentException",
    "إنستالودر_ينستالودير_جلب_افتراضي_ستامبس_فيلينام": "instaloader.instaloader.get_default_stamps_filename",
    "إنستالودر_ينستالودير_جلب_افتراضي_سيسيون_فيلينام": "instaloader.instaloader.get_default_session_filename",
    "إنستالودر_ينستالودير_جلب_ليجاسي_سيسيون_فيلينام": "instaloader.instaloader.get_legacy_session_filename",
    "إنستالودر_ينستالودير_فورمات_نص_يحتوي_مفتاح": "instaloader.instaloader.format_string_contains_key",
    "إنستالودر_ينستالودير_ينستالودير": "instaloader.instaloader.Instaloader",
    "إنستالودر_ينستالودير_ينستالودير_أغلق": "instaloader.instaloader.Instaloader.close",
    "إنستالودر_ينستالودير_ينستالودير_انونيماوس_انسخ": "instaloader.instaloader.Instaloader.anonymous_copy",
    "إنستالودر_ينستالودير_ينستالودير_بوستس_دونلود_لوب": "instaloader.instaloader.Instaloader.posts_download_loop",
    "إنستالودر_ينستالودير_ينستالودير_تشيك_بروفيل_يد": "instaloader.instaloader.Instaloader.check_profile_id",
    "إنستالودر_ينستالودير_ينستالودير_تو_عامل_لوجين": "instaloader.instaloader.Instaloader.two_factor_login",
    "إنستالودر_ينستالودير_ينستالودير_تيست_لوجين": "instaloader.instaloader.Instaloader.test_login",
    "إنستالودر_ينستالودير_ينستالودير_جلب_ستوريس": "instaloader.instaloader.Instaloader.get_stories",
    "إنستالودر_ينستالودير_ينستالودير_جلب_فيد_بوستس": "instaloader.instaloader.Instaloader.get_feed_posts",
    "إنستالودر_ينستالودير_ينستالودير_جلب_لوكاتيون_بوستس": "instaloader.instaloader.Instaloader.get_location_posts",
    "إنستالودر_ينستالودير_ينستالودير_جلب_هاشتاج_بوستس": "instaloader.instaloader.Instaloader.get_hashtag_posts",
    "إنستالودر_ينستالودير_ينستالودير_جلب_هيغليغتس": "instaloader.instaloader.Instaloader.get_highlights",
    "إنستالودر_ينستالودير_ينستالودير_جلب_يكسبلور_بوستس": "instaloader.instaloader.Instaloader.get_explore_posts",
    "إنستالودر_ينستالودير_ينستالودير_حدّث_كومينتس": "instaloader.instaloader.Instaloader.update_comments",
    "إنستالودر_ينستالودير_ينستالودير_حمّل_بروفيل_يد": "instaloader.instaloader.Instaloader.load_profile_id",
    "إنستالودر_ينستالودير_ينستالودير_حمّل_سيسيون": "instaloader.instaloader.Instaloader.load_session",
    "إنستالودر_ينستالودير_ينستالودير_حمّل_سيسيون_فروم_ملف": "instaloader.instaloader.Instaloader.load_session_from_file",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_بروفيل": "instaloader.instaloader.Instaloader.download_profile",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_بروفيليبيك": "instaloader.instaloader.Instaloader.download_profilepic",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_بروفيليبيك_يف_جديد": "instaloader.instaloader.Instaloader.download_profilepic_if_new",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_بروفيليس": "instaloader.instaloader.Instaloader.download_profiles",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_بوست": "instaloader.instaloader.Instaloader.download_post",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_بيك": "instaloader.instaloader.Instaloader.download_pic",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_تاجيد": "instaloader.instaloader.Instaloader.download_tagged",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_تيتل_بيك": "instaloader.instaloader.Instaloader.download_title_pic",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_ريلس": "instaloader.instaloader.Instaloader.download_reels",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_سافيد_بوستس": "instaloader.instaloader.Instaloader.download_saved_posts",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_ستوريتيم": "instaloader.instaloader.Instaloader.download_storyitem",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_ستوريس": "instaloader.instaloader.Instaloader.download_stories",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_فيد_بوستس": "instaloader.instaloader.Instaloader.download_feed_posts",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_لوكاتيون": "instaloader.instaloader.Instaloader.download_location",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_هاشتاج": "instaloader.instaloader.Instaloader.download_hashtag",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_هاشتاج_بروفيليبيك": "instaloader.instaloader.Instaloader.download_hashtag_profilepic",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_هيغليغت_كوفير": "instaloader.instaloader.Instaloader.download_highlight_cover",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_هيغليغتس": "instaloader.instaloader.Instaloader.download_highlights",
    "إنستالودر_ينستالودير_ينستالودير_دونلود_يجتف": "instaloader.instaloader.Instaloader.download_igtv",
    "إنستالودر_ينستالودير_ينستالودير_ساف_بروفيل_يد": "instaloader.instaloader.Instaloader.save_profile_id",
    "إنستالودر_ينستالودير_ينستالودير_ساف_سيسيون": "instaloader.instaloader.Instaloader.save_session",
    "إنستالودر_ينستالودير_ينستالودير_ساف_سيسيون_إلى_ملف": "instaloader.instaloader.Instaloader.save_session_to_file",
    "إنستالودر_ينستالودير_ينستالودير_ساف_كابتيون": "instaloader.instaloader.Instaloader.save_caption",
    "إنستالودر_ينستالودير_ينستالودير_ساف_لوكاتيون": "instaloader.instaloader.Instaloader.save_location",
    "إنستالودر_ينستالودير_ينستالودير_ساف_ميتاداتا_جسون": "instaloader.instaloader.Instaloader.save_metadata_json",
    "إنستالودر_ينستالودير_ينستالودير_فورمات_فيلينام": "instaloader.instaloader.Instaloader.format_filename",
    "إنستالودر_ينستالودير_ينستالودير_فورمات_فيلينام_ويثين_تارجيت_مسار": "instaloader.instaloader.Instaloader.format_filename_within_target_path",
    "إنستالودر_ينستالودير_ينستالودير_لوجين": "instaloader.instaloader.Instaloader.login",
    "إنستالودر_ينستالودير_ينستالودير_ينتيراكتيف_لوجين": "instaloader.instaloader.Instaloader.interactive_login",
    "إنستالودر_ينستالوديركونتيكست_افتراضي_وسير_اجينت": "instaloader.instaloadercontext.default_user_agent",
    "إنستالودر_ينستالوديركونتيكست_افتراضي_يفون_هيديرس": "instaloader.instaloadercontext.default_iphone_headers",
    "إنستالودر_ينستالوديركونتيكست_انسخ_سيسيون": "instaloader.instaloadercontext.copy_session",
    "إنستالودر_ينستالوديركونتيكست_معدل_كونترولير": "instaloader.instaloadercontext.RateController",
    "إنستالودر_ينستالوديركونتيكست_معدل_كونترولير_انتظار_قبل_كويري": "instaloader.instaloadercontext.RateController.wait_before_query",
    "إنستالودر_ينستالوديركونتيكست_معدل_كونترولير_عدد_بير_منزلق_نافذة": "instaloader.instaloadercontext.RateController.count_per_sliding_window",
    "إنستالودر_ينستالوديركونتيكست_معدل_كونترولير_كويري_ويتيم": "instaloader.instaloadercontext.RateController.query_waittime",
    "إنستالودر_ينستالوديركونتيكست_معدل_كونترولير_نوم": "instaloader.instaloadercontext.RateController.sleep",
    "إنستالودر_ينستالوديركونتيكست_معدل_كونترولير_هاندل_429": "instaloader.instaloadercontext.RateController.handle_429",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست": "instaloader.instaloadercontext.InstaloaderContext",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_أغلق": "instaloader.instaloadercontext.InstaloaderContext.close",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_اكتب_راو": "instaloader.instaloadercontext.InstaloaderContext.write_raw",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_انونيماوس_انسخ": "instaloader.instaloadercontext.InstaloaderContext.anonymous_copy",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_تو_عامل_لوجين": "instaloader.instaloadercontext.InstaloaderContext.two_factor_login",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_تيست_لوجين": "instaloader.instaloadercontext.InstaloaderContext.test_login",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_جرافقل_كويري": "instaloader.instaloadercontext.InstaloaderContext.graphql_query",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_جرافقل_نود_قائمة": "instaloader.instaloadercontext.InstaloaderContext.graphql_node_list",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_جلب_اند_اكتب_راو": "instaloader.instaloadercontext.InstaloaderContext.get_and_write_raw",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_جلب_انونيماوس_سيسيون": "instaloader.instaloadercontext.InstaloaderContext.get_anonymous_session",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_جلب_باج_بيانات": "instaloader.instaloadercontext.InstaloaderContext.get_page_data",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_جلب_جسون": "instaloader.instaloadercontext.InstaloaderContext.get_json",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_جلب_راو": "instaloader.instaloadercontext.InstaloaderContext.get_raw",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_جلب_يفون_جسون": "instaloader.instaloadercontext.InstaloaderContext.get_iphone_json",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_حدّث_كوكيس": "instaloader.instaloadercontext.InstaloaderContext.update_cookies",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_حمّل_سيسيون": "instaloader.instaloadercontext.InstaloaderContext.load_session",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_حمّل_سيسيون_فروم_ملف": "instaloader.instaloadercontext.InstaloaderContext.load_session_from_file",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_خطأ": "instaloader.instaloadercontext.InstaloaderContext.error",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_خطأ_كاتشير": "instaloader.instaloadercontext.InstaloaderContext.error_catcher",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_دو_نوم": "instaloader.instaloadercontext.InstaloaderContext.do_sleep",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_دوك_يد_جرافقل_كويري": "instaloader.instaloadercontext.InstaloaderContext.doc_id_graphql_query",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_رأس": "instaloader.instaloadercontext.InstaloaderContext.head",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_ساف_سيسيون": "instaloader.instaloadercontext.InstaloaderContext.save_session",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_ساف_سيسيون_إلى_ملف": "instaloader.instaloadercontext.InstaloaderContext.save_session_to_file",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_سجل": "instaloader.instaloadercontext.InstaloaderContext.log",
    "إنستالودر_ينستالوديركونتيكست_ينستالودير_كونتيكست_لوجين": "instaloader.instaloadercontext.InstaloaderContext.login",
}

INSTALOADER_CONSTS = {
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_IGTV_تيميستامب": "instaloader.lateststamps.LatestStamps.IGTV_TIMESTAMP",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_ISO_فورمات": "instaloader.lateststamps.LatestStamps.ISO_FORMAT",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_POST_تيميستامب": "instaloader.lateststamps.LatestStamps.POST_TIMESTAMP",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_REELS_تيميستامب": "instaloader.lateststamps.LatestStamps.REELS_TIMESTAMP",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_STORY_تيميستامب": "instaloader.lateststamps.LatestStamps.STORY_TIMESTAMP",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_بروفيل_ID": "instaloader.lateststamps.LatestStamps.PROFILE_ID",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_بروفيل_PIC": "instaloader.lateststamps.LatestStamps.PROFILE_PIC",
    "إنستالودر_لاتيستستامبس_لاتيست_ستامبس_تاجيد_تيميستامب": "instaloader.lateststamps.LatestStamps.TAGGED_TIMESTAMP",
}

IMPORT_MODULES = ['instaloader', 'instaloader.exceptions', 'instaloader.instaloader', 'instaloader.instaloadercontext', 'instaloader.lateststamps', 'instaloader.nodeiterator', 'instaloader.sectioniterator', 'instaloader.structures']
IMPORT_CHECK = r"(?<![\w.])(?:instaloader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INSTALOADER_HELP = [
    "# instaloader - إنستجرام",
]

_INSTALOADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _instaloader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INSTALOADER_CONSTS:
        return INSTALOADER_CONSTS[word]
    if word in INSTALOADER_FUNCS:
        return INSTALOADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INSTALOADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INSTALOADER_TOKEN.sub(_instaloader_replace, text)
