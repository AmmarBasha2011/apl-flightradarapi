Last updated: 2026-12-08

# مكتبة flightradarapi للغة APL

مكتبة FlightRadarAPI للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `FlightRadarAPI`.

## التثبيت

```
عمار مكتبة تحميل flightradarapi
```

أو من داخل مشروعك:

```apl
استورد FlightRadarAPI
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `FlightRadarAPI`، فلازم تكون متسطبة:

```
pip install FlightRadarAPI
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 67، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API` | `FlightRadarAPI.api.FlightRadar24API` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_باوندس` | `FlightRadarAPI.api.FlightRadar24API.get_bounds` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_باوندس_حسب_بوينت` | `FlightRadarAPI.api.FlightRadar24API.get_bounds_by_point` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_بوكماركس` | `FlightRadarAPI.api.FlightRadar24API.get_bookmarks` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_زونيس` | `FlightRadarAPI.api.FlightRadar24API.get_zones` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_فليغت_تراكير_إعداد` | `FlightRadarAPI.api.FlightRadar24API.get_flight_tracker_config` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_فليغت_ديتيلس` | `FlightRadarAPI.api.FlightRadar24API.get_flight_details` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_فليغتس` | `FlightRadarAPI.api.FlightRadar24API.get_flights` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_فولكانيك_يروبتيونس` | `FlightRadarAPI.api.FlightRadar24API.get_volcanic_eruptions` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_كاونتري_علم` | `FlightRadarAPI.api.FlightRadar24API.get_country_flag` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_لوجين_بيانات` | `FlightRadarAPI.api.FlightRadar24API.get_login_data` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_موست_تراكيد` | `FlightRadarAPI.api.FlightRadar24API.get_most_tracked` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_هيستوري_بيانات` | `FlightRadarAPI.api.FlightRadar24API.get_history_data` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_يربورت` | `FlightRadarAPI.api.FlightRadar24API.get_airport` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_يربورت_ديتيلس` | `FlightRadarAPI.api.FlightRadar24API.get_airport_details` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_يربورت_ديسروبتيونس` | `FlightRadarAPI.api.FlightRadar24API.get_airport_disruptions` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_يربورتس` | `FlightRadarAPI.api.FlightRadar24API.get_airports` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_يرلين_لوجو` | `FlightRadarAPI.api.FlightRadar24API.get_airline_logo` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_جلب_يرلينيس` | `FlightRadarAPI.api.FlightRadar24API.get_airlines` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_سيرتش` | `FlightRadarAPI.api.FlightRadar24API.search` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_ضبط_فليغت_تراكير_إعداد` | `FlightRadarAPI.api.FlightRadar24API.set_flight_tracker_config` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_لوجاوت` | `FlightRadarAPI.api.FlightRadar24API.logout` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_لوجين` | `FlightRadarAPI.api.FlightRadar24API.login` | دالة |
| `فليغت_رادار_API_ابي_فليغت_رادار_24_API_هل_لوجيد_ين` | `FlightRadarAPI.api.FlightRadar24API.is_logged_in` | دالة |
| `فليغت_رادار_API_بارسيرس_بارس_يربورتس_باج` | `FlightRadarAPI.parsers.parse_airports_page` | دالة |
| `فليغت_رادار_API_بارسيرس_بارس_يربورتس_فهرس` | `FlightRadarAPI.parsers.parse_airports_index` | دالة |
| `فليغت_رادار_API_بارسيرس_بارس_يرلينيس_هتمل` | `FlightRadarAPI.parsers.parse_airlines_html` | دالة |
| `فليغت_رادار_API_بارسيرس_بارس_ينيرتيا_باج` | `FlightRadarAPI.parsers.parse_inertia_page` | دالة |
| `فليغت_رادار_API_بارسيرس_كاونتري_إلى_سلوج` | `FlightRadarAPI.parsers.country_to_slug` | دالة |
| `فليغت_رادار_API_ريكويست_API_ريكويست` | `FlightRadarAPI.request.APIRequest` | دالة |
| `فليغت_رادار_API_ريكويست_API_ريكويست_جلب_بايتات_كونتينت` | `FlightRadarAPI.request.APIRequest.get_bytes_content` | دالة |
| `فليغت_رادار_API_ريكويست_API_ريكويست_جلب_جسون_كونتينت` | `FlightRadarAPI.request.APIRequest.get_json_content` | دالة |
| `فليغت_رادار_API_ريكويست_API_ريكويست_جلب_ريسبونس_وبجيكت` | `FlightRadarAPI.request.APIRequest.get_response_object` | دالة |
| `فليغت_رادار_API_ريكويست_API_ريكويست_جلب_ستاتوس_كود` | `FlightRadarAPI.request.APIRequest.get_status_code` | دالة |
| `فليغت_رادار_API_ريكويست_API_ريكويست_جلب_كونتينت` | `FlightRadarAPI.request.APIRequest.get_content` | دالة |
| `فليغت_رادار_API_ريكويست_API_ريكويست_جلب_هيديرس` | `FlightRadarAPI.request.APIRequest.get_headers` | دالة |
| `فليغت_رادار_API_ريكويست_API_كلينت` | `FlightRadarAPI.request.APIClient` | دالة |
| `فليغت_رادار_API_ريكويست_API_كلينت_احذف_كوكي` | `FlightRadarAPI.request.APIClient.delete_cookie` | دالة |
| `فليغت_رادار_API_ريكويست_API_كلينت_امسح_كوكيس` | `FlightRadarAPI.request.APIClient.clear_cookies` | دالة |
| `فليغت_رادار_API_ريكويست_API_كلينت_جلب_كوكي` | `FlightRadarAPI.request.APIClient.get_cookie` | دالة |
| `فليغت_رادار_API_ريكويست_API_كلينت_ريكويست` | `FlightRadarAPI.request.APIClient.request` | دالة |
| `فليغت_رادار_API_ريكويست_API_كلينت_ريكويست_ستاندالون` | `FlightRadarAPI.request.APIClient.request_standalone` | دالة |
| `فليغت_رادار_API_ريكويست_إعادة_محاولة_بوليسي` | `FlightRadarAPI.request.RetryPolicy` | دالة |
| `فليغت_رادار_API_ريكويست_إعادة_محاولة_بوليسي_نوم_فور` | `FlightRadarAPI.request.RetryPolicy.sleep_for` | دالة |
| `فليغت_رادار_API_فليغت_تراكير_إعداد_فليغت_تراكير_إعداد` | `FlightRadarAPI.flight_tracker_config.FlightTrackerConfig` | دالة |
| `فليغت_رادار_API_كور_كاونتريس` | `FlightRadarAPI.core.Countries` | دالة |
| `فليغت_رادار_API_كور_كور` | `FlightRadarAPI.core.Core` | دالة |
| `فليغت_رادار_API_يرورس_ديكومبريسيون_حد_خطأ` | `FlightRadarAPI.errors.DecompressionLimitError` | دالة |
| `فليغت_رادار_API_يرورس_فليغت_رادار_خطأ` | `FlightRadarAPI.errors.FlightRadarError` | دالة |
| `فليغت_رادار_API_يرورس_كلاودفلار_خطأ` | `FlightRadarAPI.errors.CloudflareError` | دالة |
| `فليغت_رادار_API_يرورس_لوجين_خطأ` | `FlightRadarAPI.errors.LoginError` | دالة |
| `فليغت_رادار_API_يرورس_يربورت_نوت_فاوند_خطأ` | `FlightRadarAPI.errors.AirportNotFoundError` | دالة |
| `فليغت_رادار_API_ينتيتيس_فليغت_فليغت` | `FlightRadarAPI.entities.flight.Flight` | دالة |
| `فليغت_رادار_API_ينتيتيس_فليغت_فليغت_تشيك_معلومات` | `FlightRadarAPI.entities.flight.Flight.check_info` | دالة |
| `فليغت_رادار_API_ينتيتيس_فليغت_فليغت_جلب_التيتود` | `FlightRadarAPI.entities.flight.Flight.get_altitude` | دالة |
| `فليغت_رادار_API_ينتيتيس_فليغت_فليغت_جلب_جراوند_سبيد` | `FlightRadarAPI.entities.flight.Flight.get_ground_speed` | دالة |
| `فليغت_رادار_API_ينتيتيس_فليغت_فليغت_جلب_فليغت_ليفيل` | `FlightRadarAPI.entities.flight.Flight.get_flight_level` | دالة |
| `فليغت_رادار_API_ينتيتيس_فليغت_فليغت_جلب_فيرتيكال_سبيد` | `FlightRadarAPI.entities.flight.Flight.get_vertical_speed` | دالة |
| `فليغت_رادار_API_ينتيتيس_فليغت_فليغت_جلب_هيدينج` | `FlightRadarAPI.entities.flight.Flight.get_heading` | دالة |
| `فليغت_رادار_API_ينتيتيس_فليغت_فليغت_ضبط_فليغت_ديتيلس` | `FlightRadarAPI.entities.flight.Flight.set_flight_details` | دالة |
| `فليغت_رادار_API_ينتيتيس_يربورت_يربورت` | `FlightRadarAPI.entities.airport.Airport` | دالة |
| `فليغت_رادار_API_ينتيتيس_يربورت_يربورت_ضبط_يربورت_ديتيلس` | `FlightRadarAPI.entities.airport.Airport.set_airport_details` | دالة |
| `فليغت_رادار_API_ينتيتيس_يربورت_يربورت_فروم_باسيك_معلومات` | `FlightRadarAPI.entities.airport.Airport.from_basic_info` | دالة |
| `فليغت_رادار_API_ينتيتيس_يربورت_يربورت_فروم_ديتيلس` | `FlightRadarAPI.entities.airport.Airport.from_details` | دالة |
| `فليغت_رادار_API_ينتيتيس_يربورت_يربورت_فروم_معلومات` | `FlightRadarAPI.entities.airport.Airport.from_info` | دالة |
| `فليغت_رادار_API_ينتيتيس_ينتيتي_ينتيتي` | `FlightRadarAPI.entities.entity.Entity` | دالة |
| `فليغت_رادار_API_ينتيتيس_ينتيتي_ينتيتي_جلب_ديستانك_فروم` | `FlightRadarAPI.entities.entity.Entity.get_distance_from` | دالة |
| `فليغت_رادار_API_ابي_FEED_EMPTY_ريتريس` | `FlightRadarAPI.api.FEED_EMPTY_RETRIES` | ثابت |
| `فليغت_رادار_API_بارسيرس_يرلينيس_PATH_بريفيكس` | `FlightRadarAPI.parsers.AIRLINES_PATH_PREFIX` | ثابت |
| `فليغت_رادار_API_ريكويست_MAX_ريسبونس_BYTES` | `FlightRadarAPI.request.MAX_RESPONSE_BYTES` | ثابت |
| `فليغت_رادار_API_ريكويست_افتراضي_يمبيرسونات` | `FlightRadarAPI.request.DEFAULT_IMPERSONATE` | ثابت |
| `فليغت_رادار_API_ينتيتيس_ينتيتي_EARTH_راديوس_KM` | `FlightRadarAPI.entities.entity.EARTH_RADIUS_KM` | ثابت |
