"""مولّد تلقائياً — مكتبة flightradarapi لـ APL.

مكتبة FlightRadarAPI للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية FlightRadarAPI، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLIGHTRADARAPI_FUNCS = {
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API": "FlightRadarAPI.api.FlightRadar24API",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_باوندس": "FlightRadarAPI.api.FlightRadar24API.get_bounds",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_باوندس_حسب_بوينت": "FlightRadarAPI.api.FlightRadar24API.get_bounds_by_point",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_بوكماركس": "FlightRadarAPI.api.FlightRadar24API.get_bookmarks",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_زونيس": "FlightRadarAPI.api.FlightRadar24API.get_zones",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_فليغت_تراكير_إعداد": "FlightRadarAPI.api.FlightRadar24API.get_flight_tracker_config",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_فليغت_ديتيلس": "FlightRadarAPI.api.FlightRadar24API.get_flight_details",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_فليغتس": "FlightRadarAPI.api.FlightRadar24API.get_flights",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_فولكانيك_يروبتيونس": "FlightRadarAPI.api.FlightRadar24API.get_volcanic_eruptions",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_كاونتري_علم": "FlightRadarAPI.api.FlightRadar24API.get_country_flag",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_لوجين_بيانات": "FlightRadarAPI.api.FlightRadar24API.get_login_data",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_موست_تراكيد": "FlightRadarAPI.api.FlightRadar24API.get_most_tracked",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_هيستوري_بيانات": "FlightRadarAPI.api.FlightRadar24API.get_history_data",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_يربورت": "FlightRadarAPI.api.FlightRadar24API.get_airport",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_يربورت_ديتيلس": "FlightRadarAPI.api.FlightRadar24API.get_airport_details",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_يربورت_ديسروبتيونس": "FlightRadarAPI.api.FlightRadar24API.get_airport_disruptions",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_يربورتس": "FlightRadarAPI.api.FlightRadar24API.get_airports",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_يرلين_لوجو": "FlightRadarAPI.api.FlightRadar24API.get_airline_logo",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_يرلينيس": "FlightRadarAPI.api.FlightRadar24API.get_airlines",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_سيرتش": "FlightRadarAPI.api.FlightRadar24API.search",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_ضبط_فليغت_تراكير_إعداد": "FlightRadarAPI.api.FlightRadar24API.set_flight_tracker_config",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_لوجاوت": "FlightRadarAPI.api.FlightRadar24API.logout",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_لوجين": "FlightRadarAPI.api.FlightRadar24API.login",
    "فليغت_رادار_API_ابي_فليغت_رادار_24_API_هل_لوجيد_ين": "FlightRadarAPI.api.FlightRadar24API.is_logged_in",
    "فليغت_رادار_API_بارسيرس_بارس_يربورتس_باج": "FlightRadarAPI.parsers.parse_airports_page",
    "فليغت_رادار_API_بارسيرس_بارس_يربورتس_فهرس": "FlightRadarAPI.parsers.parse_airports_index",
    "فليغت_رادار_API_بارسيرس_بارس_يرلينيس_هتمل": "FlightRadarAPI.parsers.parse_airlines_html",
    "فليغت_رادار_API_بارسيرس_بارس_ينيرتيا_باج": "FlightRadarAPI.parsers.parse_inertia_page",
    "فليغت_رادار_API_بارسيرس_كاونتري_إلى_سلوج": "FlightRadarAPI.parsers.country_to_slug",
    "فليغت_رادار_API_ريكويست_API_ريكويست": "FlightRadarAPI.request.APIRequest",
    "فليغت_رادار_API_ريكويست_API_ريكويست_جلب_بايتات_كونتينت": "FlightRadarAPI.request.APIRequest.get_bytes_content",
    "فليغت_رادار_API_ريكويست_API_ريكويست_جلب_جسون_كونتينت": "FlightRadarAPI.request.APIRequest.get_json_content",
    "فليغت_رادار_API_ريكويست_API_ريكويست_جلب_ريسبونس_وبجيكت": "FlightRadarAPI.request.APIRequest.get_response_object",
    "فليغت_رادار_API_ريكويست_API_ريكويست_جلب_ستاتوس_كود": "FlightRadarAPI.request.APIRequest.get_status_code",
    "فليغت_رادار_API_ريكويست_API_ريكويست_جلب_كونتينت": "FlightRadarAPI.request.APIRequest.get_content",
    "فليغت_رادار_API_ريكويست_API_ريكويست_جلب_هيديرس": "FlightRadarAPI.request.APIRequest.get_headers",
    "فليغت_رادار_API_ريكويست_API_كلينت": "FlightRadarAPI.request.APIClient",
    "فليغت_رادار_API_ريكويست_API_كلينت_احذف_كوكي": "FlightRadarAPI.request.APIClient.delete_cookie",
    "فليغت_رادار_API_ريكويست_API_كلينت_امسح_كوكيس": "FlightRadarAPI.request.APIClient.clear_cookies",
    "فليغت_رادار_API_ريكويست_API_كلينت_جلب_كوكي": "FlightRadarAPI.request.APIClient.get_cookie",
    "فليغت_رادار_API_ريكويست_API_كلينت_ريكويست": "FlightRadarAPI.request.APIClient.request",
    "فليغت_رادار_API_ريكويست_API_كلينت_ريكويست_ستاندالون": "FlightRadarAPI.request.APIClient.request_standalone",
    "فليغت_رادار_API_ريكويست_إعادة_محاولة_بوليسي": "FlightRadarAPI.request.RetryPolicy",
    "فليغت_رادار_API_ريكويست_إعادة_محاولة_بوليسي_نوم_فور": "FlightRadarAPI.request.RetryPolicy.sleep_for",
    "فليغت_رادار_API_فليغت_تراكير_إعداد_فليغت_تراكير_إعداد": "FlightRadarAPI.flight_tracker_config.FlightTrackerConfig",
    "فليغت_رادار_API_كور_كاونتريس": "FlightRadarAPI.core.Countries",
    "فليغت_رادار_API_كور_كور": "FlightRadarAPI.core.Core",
    "فليغت_رادار_API_يرورس_ديكومبريسيون_حد_خطأ": "FlightRadarAPI.errors.DecompressionLimitError",
    "فليغت_رادار_API_يرورس_فليغت_رادار_خطأ": "FlightRadarAPI.errors.FlightRadarError",
    "فليغت_رادار_API_يرورس_كلاودفلار_خطأ": "FlightRadarAPI.errors.CloudflareError",
    "فليغت_رادار_API_يرورس_لوجين_خطأ": "FlightRadarAPI.errors.LoginError",
    "فليغت_رادار_API_يرورس_يربورت_نوت_فاوند_خطأ": "FlightRadarAPI.errors.AirportNotFoundError",
    "فليغت_رادار_API_ينتيتيس_فليغت_فليغت": "FlightRadarAPI.entities.flight.Flight",
    "فليغت_رادار_API_ينتيتيس_فليغت_فليغت_تشيك_معلومات": "FlightRadarAPI.entities.flight.Flight.check_info",
    "فليغت_رادار_API_ينتيتيس_فليغت_فليغت_جلب_التيتود": "FlightRadarAPI.entities.flight.Flight.get_altitude",
    "فليغت_رادار_API_ينتيتيس_فليغت_فليغت_جلب_جراوند_سبيد": "FlightRadarAPI.entities.flight.Flight.get_ground_speed",
    "فليغت_رادار_API_ينتيتيس_فليغت_فليغت_جلب_فليغت_ليفيل": "FlightRadarAPI.entities.flight.Flight.get_flight_level",
    "فليغت_رادار_API_ينتيتيس_فليغت_فليغت_جلب_فيرتيكال_سبيد": "FlightRadarAPI.entities.flight.Flight.get_vertical_speed",
    "فليغت_رادار_API_ينتيتيس_فليغت_فليغت_جلب_هيدينج": "FlightRadarAPI.entities.flight.Flight.get_heading",
    "فليغت_رادار_API_ينتيتيس_فليغت_فليغت_ضبط_فليغت_ديتيلس": "FlightRadarAPI.entities.flight.Flight.set_flight_details",
    "فليغت_رادار_API_ينتيتيس_يربورت_يربورت": "FlightRadarAPI.entities.airport.Airport",
    "فليغت_رادار_API_ينتيتيس_يربورت_يربورت_ضبط_يربورت_ديتيلس": "FlightRadarAPI.entities.airport.Airport.set_airport_details",
    "فليغت_رادار_API_ينتيتيس_يربورت_يربورت_فروم_باسيك_معلومات": "FlightRadarAPI.entities.airport.Airport.from_basic_info",
    "فليغت_رادار_API_ينتيتيس_يربورت_يربورت_فروم_ديتيلس": "FlightRadarAPI.entities.airport.Airport.from_details",
    "فليغت_رادار_API_ينتيتيس_يربورت_يربورت_فروم_معلومات": "FlightRadarAPI.entities.airport.Airport.from_info",
    "فليغت_رادار_API_ينتيتيس_ينتيتي_ينتيتي": "FlightRadarAPI.entities.entity.Entity",
    "فليغت_رادار_API_ينتيتيس_ينتيتي_ينتيتي_جلب_ديستانك_فروم": "FlightRadarAPI.entities.entity.Entity.get_distance_from",
}

FLIGHTRADARAPI_CONSTS = {
    "فليغت_رادار_API_ابي_FEED_EMPTY_ريتريس": "FlightRadarAPI.api.FEED_EMPTY_RETRIES",
    "فليغت_رادار_API_بارسيرس_يرلينيس_PATH_بريفيكس": "FlightRadarAPI.parsers.AIRLINES_PATH_PREFIX",
    "فليغت_رادار_API_ريكويست_MAX_ريسبونس_BYTES": "FlightRadarAPI.request.MAX_RESPONSE_BYTES",
    "فليغت_رادار_API_ريكويست_افتراضي_يمبيرسونات": "FlightRadarAPI.request.DEFAULT_IMPERSONATE",
    "فليغت_رادار_API_ينتيتيس_ينتيتي_EARTH_راديوس_KM": "FlightRadarAPI.entities.entity.EARTH_RADIUS_KM",
}

IMPORT_MODULES = ['FlightRadarAPI', 'FlightRadarAPI.api', 'FlightRadarAPI.core', 'FlightRadarAPI.entities.airport', 'FlightRadarAPI.entities.entity', 'FlightRadarAPI.entities.flight', 'FlightRadarAPI.errors', 'FlightRadarAPI.flight_tracker_config', 'FlightRadarAPI.parsers', 'FlightRadarAPI.request']
IMPORT_CHECK = r"(?<![\w.])(?:FlightRadarAPI)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLIGHTRADARAPI_HELP = [
    "# flightradarapi - مكتبة FlightRadarAPI للغة APL",
]

_FLIGHTRADARAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flightradarapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLIGHTRADARAPI_CONSTS:
        return FLIGHTRADARAPI_CONSTS[word]
    if word in FLIGHTRADARAPI_FUNCS:
        return FLIGHTRADARAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLIGHTRADARAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLIGHTRADARAPI_TOKEN.sub(_flightradarapi_replace, text)
