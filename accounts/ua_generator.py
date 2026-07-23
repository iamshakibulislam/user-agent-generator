import random

ANDROID_VERSIONS = ["10", "11", "12", "13", "14", "15", "16"]
ANDROID_DEVICES = [
    "CPH2179", "SM-S926N", "2105110G", "CPH2581", "RMX3810", "CPH2527",
    "22101316C", "SM-A356E", "RMX3780", "RMX3720", "XT2239-2", "LIO-AL00",
    "V2237", "CPH2333", "RMX3800", "SM-A736B", "RMX3741", "SM-F900F",
    "SM-A145F", "CPH2447", "RMX3910", "SM-S911N", "XT2341-2", "REA-AN10",
    "SM-M055F", "CPH2401", "23021RAAEG", "CPH2449", "2210132G", "BVL-AN16",
    "RMX3310", "22101316I", "RMX3921", "RMX3640", "CPH2051", "SM-G996B",
    "RMX3320", "OCE-AN50", "23028RA60L", "XT2307-1", "V2318", "V2097",
    "CPH2349", "SM-F707B", "DN2101", "CPH2139", "CPH2451", "Infinix X6833",
    "CPH2457", "24053PX3DC", "2405CPX3DG", "RMX3909", "RMX3260", "CPH2415",
    "RMX3880", "LGE-AN20", "23124RA7EO", "SM-S918U", "V2253", "CPH2399",
    "SM-G973F", "RMX3392", "TECNO-CK7n", "SM-S921N", "SM-F946B", "CMA-AN10",
    "M2101K7AI", "SM-M022F", "A141", "RMX3900", "CPH2477", "TECNO-KI7",
    "RMX3520", "SM-A022F", "V2308",
]

ANDROID_BUILDS = [
    "TQ1A.230105.002", "SQ3A.220605.009.B1", "AP1A.240705.007.A1",
    "BP2A.250605.031.A3", "TKQ1.230705.001", "SP1A.210812.016.C1",
    "AP3A.241005.015.A1", "SP2A.220405.004", "BP1A.250901.027",
    "RQ1A.210205.004", "TQ3A.230805.001", "AP3A.241105.008",
    "AP1A.240505.004", "SQ3A.220705.004",
]

CHROME_VERSIONS = ["142.0.7444.102", "141.0.7357.89", "140.0.7309.112", "139.0.6918.45"]

IPHONE_OS_VERSIONS = {
    "16.0": "20A362", "16.0.1": "20A371", "16.0.2": "20A380", "16.0.3": "20A392",
    "16.1": "20B82", "16.1.1": "20B101", "16.2": "20C65",
    "16.3": "20D47", "16.3.1": "20D67", "16.4.1": "20E252",
    "16.5": "20F66", "16.5.1": "20F75", "16.6": "20G75",
    "16.7": "20H18", "16.7.1": "20H30", "16.7.2": "20H115", "16.7.5": "20H307",
    "16.7.7": "20H330", "16.7.10": "20H350",
    "17.0": "21A329", "17.0.3": "21A360", "17.1": "21B74",
    "17.1.1": "21B91", "17.2": "21C62", "17.3.1": "21D61",
    "17.4": "21E219", "17.4.1": "21E236", "17.5": "21F79", "17.5.1": "21F90",
    "17.6": "21G80", "17.6.1": "21G93", "17.7": "21H16",
    "17.7.1": "21H210", "17.7.2": "21H221", "17.7.3": "21H307",
    "18.0": "22A3354", "18.0.1": "22A346", "18.1": "22B83",
    "18.1.1": "22B91", "18.2": "22C152", "18.3": "22D63", "18.3.1": "22D68",
    "18.4": "22E253", "18.5": "22F76", "18.5.1": "22F90",
}

IPHONE_DEVICE_IOS_RANGES = {
    "iPhone13,1": ("14.1", "18.5"), "iPhone13,2": ("14.1", "18.5"),
    "iPhone13,3": ("14.1", "18.5"), "iPhone13,4": ("14.1", "18.5"),
    "iPhone14,4": ("15.0", "18.5"), "iPhone14,5": ("15.0", "18.5"),
    "iPhone14,2": ("15.0", "18.5"), "iPhone14,3": ("15.0", "18.5"),
    "iPhone14,7": ("16.0", "18.5"), "iPhone14,8": ("16.0", "18.5"),
    "iPhone15,2": ("16.0", "18.5"), "iPhone15,3": ("16.0", "18.5"),
    "iPhone15,4": ("17.0", "18.5"), "iPhone15,5": ("17.0", "18.5"),
    "iPhone16,1": ("17.0", "18.5"), "iPhone16,2": ("17.0", "18.5"),
    "iPhone17,3": ("18.0", "18.5"), "iPhone17,4": ("18.0", "18.5"),
    "iPhone17,1": ("18.0", "18.5"), "iPhone17,2": ("18.0", "18.5"),
}

IPHONE_FB_VERSIONS = {
    "569.0.0.55.71": "1012639507",
    "568.0.0.66.71": "1009145310",
    "566.1.0.59.72": "998154334",
}

IPHONE_FB_PREFIX_MAP = {
    "1012639507": "101",
    "1009145310": "100",
    "998154334": "998",
}

IPHONE_LANGUAGES = ["en_US", "en_GB", "es_US", "fr_FR"]
IPHONE_SCREEN_SCALING = ["2", "3"]

_fbrv_used = set()

def _generate_unique_fbrv(fb_build):
    prefix = IPHONE_FB_PREFIX_MAP.get(fb_build, "700")
    while True:
        suffix = "".join(random.choices("0123456789", k=6))
        fbrv = prefix + suffix
        if fbrv not in _fbrv_used:
            _fbrv_used.add(fbrv)
            return fbrv

def _parse_ios_version(version):
    return tuple(map(int, version.split('.')))

IPAD_OS_VERSIONS = {
    "16.2": "20C65", "16.5": "20F66", "16.7.1": "20H30",
    "17.0": "21A329", "17.2": "21C62", "17.3.1": "21D61",
    "17.5": "21F79", "17.6.1": "21G93", "17.7": "21H16",
    "18.0": "22A3354", "18.1": "22B83", "18.3": "22D57",
    "18.4": "22E240", "18.5": "22F76",
}

MACOS_VERSIONS = ["10_15_7", "11_7_10", "12_7_6", "13_7", "14_7", "15_3_1"]
SAFARI_VERSIONS = ["16.6", "17.4.1", "17.5", "17.6", "18.1.1", "18.3", "18.5"]

WINDOWS_10_BUILDS = [
    "10.0.19041", "10.0.19042", "10.0.19043", "10.0.19044", "10.0.19045",
]
WINDOWS_11_BUILDS = [
    "10.0.22000", "10.0.22621", "10.0.22631", "10.0.26100", "10.0.26120",
]

WINDOWS_7_BUILDS = ["6.1.7601"]
WINDOWS_8_BUILDS = ["6.2.9200", "6.3.9600"]

FIREFOX_VERSIONS = ["129.0", "130.0", "131.0", "132.0", "133.0", "134.0", "135.0", "136.0", "137.0"]

EDGE_VERSIONS = ["142.0.7444.102", "141.0.7357.89", "140.0.7309.112"]

OPERA_VERSIONS = ["117.0.5408.53", "116.0.5366.35", "115.0.5322.77"]

FB_VERSIONS = ["540.0.0.44.68", "538.0.0.30.105", "536.0.0.22.89", "534.1.0.26.71"]
IG_VERSIONS = ["408.0.0.0.45", "407.0.0.20.82", "406.0.0.16.72", "405.0.0.14.68"]

COUNTRY_LOCALES = {
    "Random": ["en_US", "en_GB", "en_CA", "en_AU", "en_IN", "fr_FR", "de_DE", "it_IT", "es_ES", "bn_BD"],
    "USA": ["en_US"],
    "UK": ["en_GB"],
    "Canada": ["en_CA"],
    "Australia": ["en_AU"],
    "India": ["en_IN", "hi_IN"],
    "Bangladesh": ["bn_BD", "en_US"],
    "France": ["fr_FR"],
    "Germany": ["de_DE"],
    "Italy": ["it_IT"],
    "Spain": ["es_ES"],
}

DEVICE_DPI = [320, 360, 420, 440, 450, 480, 560, 640]
RESOLUTIONS = ["1080x2340", "1080x2400", "1440x3088", "1440x3200", "720x1600", "1080x1920"]

MANUFACTURERS = {
    "CPH": "oneplus", "SM-": "samsung", "RMX": "realme", "XT": "motorola",
    "LIO-": "huawei", "V2": "vivo", "Infinix": "infinix", "TECNO": "tecno",
    "CMA-": "xiaomi", "M2": "xiaomi", "A1": "xiaomi", "240": "xiaomi",
    "23021": "xiaomi", "22101": "xiaomi", "2207": "xiaomi", "2105": "xiaomi",
    "OCE-": "huawei", "BVL-": "huawei", "REA-": "huawei", "LGE-": "huawei",
    "DN2": "oneplus",
}

OS_OPTIONS = ["Android", "iPhone", "iPad", "Windows", "macOS"]
BROWSER_OPTIONS = ["Chrome", "Firefox", "Edge", "Opera", "Safari", "None"]
INAPP_OPTIONS = ["None", "Facebook", "FBLite", "Instagram", "Twitter", "LinkedIn", "Snapchat", "TikTok", "Youtube"]
COUNTRY_OPTIONS = list(COUNTRY_LOCALES.keys())


def _parse_list(raw):
    if not raw or not raw.strip():
        return []
    items = []
    for line in raw.strip().split("\n"):
        line = line.strip().rstrip(",")
        if line:
            items.append(line)
    return items


def _merge_lists(builtin_list, custom_list):
    if custom_list:
        return custom_list
    return builtin_list


def _get_manufacturer(device):
    for prefix, mfr in MANUFACTURERS.items():
        if device.startswith(prefix):
            return mfr
    return "generic"


def _pick_locale(country):
    locales = COUNTRY_LOCALES.get(country, ["en_US"])
    return random.choice(locales)


def _generate_android_ua(chrome_ver=None, custom_builds=None):
    ver = chrome_ver or random.choice(CHROME_VERSIONS)
    android_ver = random.choice(ANDROID_VERSIONS)
    device = random.choice(ANDROID_DEVICES)
    return f"Mozilla/5.0 (Linux; Android {android_ver}; {device}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{ver} Mobile Safari/537.36"


def _generate_iphone_ua(custom_builds=None):
    device_model = random.choice(list(IPHONE_DEVICE_IOS_RANGES.keys()))
    min_ios_str, max_ios_str = IPHONE_DEVICE_IOS_RANGES[device_model]

    min_ios = _parse_ios_version(min_ios_str)
    max_ios = _parse_ios_version(max_ios_str)

    ios_ver, build = random.choice(list(IPHONE_OS_VERSIONS.items()))
    while _parse_ios_version(ios_ver) < min_ios or _parse_ios_version(ios_ver) > max_ios:
        ios_ver, build = random.choice(list(IPHONE_OS_VERSIONS.items()))

    ios_underscored = ios_ver.replace(".", "_")
    safari_ver = random.choice(SAFARI_VERSIONS)
    return f"Mozilla/5.0 (iPhone; CPU iPhone OS {ios_underscored} like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/{safari_ver} Mobile/{build} Safari/604.1"


def _generate_ipad_ua(custom_builds=None):
    versions = IPAD_OS_VERSIONS
    ios_ver, build = random.choice(list(versions.items()))
    ios_underscored = ios_ver.replace(".", "_")
    safari_ver = random.choice(SAFARI_VERSIONS)
    return f"Mozilla/5.0 (iPad; CPU OS {ios_underscored} like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/{safari_ver} Mobile/{build} Safari/604.1"


def _generate_iphone_fb_ua():
    device_model = random.choice(list(IPHONE_DEVICE_IOS_RANGES.keys()))
    min_ios_str, max_ios_str = IPHONE_DEVICE_IOS_RANGES[device_model]
    min_ios = _parse_ios_version(min_ios_str)
    max_ios = _parse_ios_version(max_ios_str)

    ios_ver, build = random.choice(list(IPHONE_OS_VERSIONS.items()))
    while _parse_ios_version(ios_ver) < min_ios or _parse_ios_version(ios_ver) > max_ios:
        ios_ver, build = random.choice(list(IPHONE_OS_VERSIONS.items()))

    fb_version, fb_build = random.choice(list(IPHONE_FB_VERSIONS.items()))

    fbss = random.choice(IPHONE_SCREEN_SCALING)
    language = random.choice(IPHONE_LANGUAGES)

    extra = ""
    fbrv_part = ""

    if random.random() < 0.1:
        extra = ";FBOP/80"
    else:
        fbrv = _generate_unique_fbrv(fb_build)
        fbrv_part = f";FBOP/5;FBRV/{fbrv}"
        if random.random() < 0.9:
            fbrv_part += ";IABMV/1"

    ios_underscored = ios_ver.replace(".", "_")

    return (f"Mozilla/5.0 (iPhone; CPU iPhone OS {ios_underscored} like Mac OS X) "
            f"AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/{build} "
            f"[FBAN/FBIOS;FBAV/{fb_version};FBBV/{fb_build};FBDV/{device_model};FBMD/iPhone;FBSN/iOS;"
            f"FBSV/{ios_ver};FBSS/{fbss};FBID/phone;FBLC/{language}{extra}{fbrv_part}]")


def _generate_windows_ua(browser, chrome_ver=None, edge_ver=None, firefox_ver=None, custom_builds=None):
    if browser in ("None", "Safari"):
        browser = "Chrome"

    if custom_builds:
        win_builds = custom_builds
    else:
        version_pool = random.choices(
            [WINDOWS_7_BUILDS, WINDOWS_8_BUILDS, WINDOWS_10_BUILDS, WINDOWS_11_BUILDS],
            weights=[25, 25, 25, 25],
            k=1
        )[0]
        win_builds = version_pool

    nt_build = random.choice(win_builds)

    if browser == "Firefox":
        ff_ver = firefox_ver or random.choice(FIREFOX_VERSIONS)
        return f"Mozilla/5.0 (Windows NT {nt_build}; Win64; x64; rv:{ff_ver}) Gecko/20100101 Firefox/{ff_ver}"
    if browser == "Edge":
        ver = edge_ver or random.choice(EDGE_VERSIONS)
        return f"Mozilla/5.0 (Windows NT {nt_build}; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{ver} Safari/537.36 Edg/{ver}"
    if browser == "Opera":
        ver = chrome_ver or random.choice(CHROME_VERSIONS)
        opera_ver = random.choice(OPERA_VERSIONS)
        return f"Mozilla/5.0 (Windows NT {nt_build}; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{ver} Safari/537.36 OPR/{opera_ver}"
    ver = chrome_ver or random.choice(CHROME_VERSIONS)
    return f"Mozilla/5.0 (Windows NT {nt_build}; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{ver} Safari/537.36"


def _generate_macos_ua(browser, chrome_ver=None, edge_ver=None, firefox_ver=None, custom_builds=None):
    mac_ver = random.choice(MACOS_VERSIONS)
    if browser == "Firefox":
        ff_ver = firefox_ver or random.choice(FIREFOX_VERSIONS)
        return f"Mozilla/5.0 (Macintosh; Intel Mac OS X {mac_ver}; rv:{ff_ver}) Gecko/20100101 Firefox/{ff_ver}"
    if browser == "Edge":
        ver = edge_ver or random.choice(EDGE_VERSIONS)
        return f"Mozilla/5.0 (Macintosh; Intel Mac OS X {mac_ver}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{ver} Safari/537.36 Edg/{ver}"
    if browser == "Opera":
        ver = chrome_ver or random.choice(CHROME_VERSIONS)
        opera_ver = random.choice(OPERA_VERSIONS)
        return f"Mozilla/5.0 (Macintosh; Intel Mac OS X {mac_ver}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{ver} Safari/537.36 OPR/{opera_ver}"
    if browser == "Chrome":
        ver = chrome_ver or random.choice(CHROME_VERSIONS)
        return f"Mozilla/5.0 (Macintosh; Intel Mac OS X {mac_ver}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{ver} Safari/537.36"
    safari_ver = random.choice(SAFARI_VERSIONS)
    return f"Mozilla/5.0 (Macintosh; Intel Mac OS X {mac_ver}) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/{safari_ver} Safari/605.1.15"


def _generate_inapp_ua(app, os_type="Android", chrome_ver=None, country="Random", custom_builds=None, custom_versions=None):
    if app == "Facebook" and os_type == "iPhone":
        return _generate_iphone_fb_ua()

    ver = chrome_ver or random.choice(CHROME_VERSIONS)
    android_ver = random.choice(ANDROID_VERSIONS)
    device = random.choice(ANDROID_DEVICES)
    locale = _pick_locale(country)
    manufacturer = _get_manufacturer(device)
    codename = device.lower().replace(" ", "")

    if custom_builds:
        android_builds = custom_builds
    else:
        android_builds = ANDROID_BUILDS

    build = random.choice(android_builds)

    if app == "Facebook":
        fb_ver = random.choice(_merge_lists(FB_VERSIONS, custom_versions or []))
        return f"Mozilla/5.0 (Linux; Android {android_ver}; {device} Build/{build}; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/{ver} Mobile Safari/537.36 [FB_IAB/FB4A;FBAV/{fb_ver};]"

    if app == "FBLite":
        fb_ver = random.choice(_merge_lists(FB_VERSIONS, custom_versions or []))
        return f"Mozilla/5.0 (Linux; Android {android_ver}; {device} Build/{build}; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/{ver} Mobile Safari/537.36 [FB_IAB/FB4A;FBAV/{fb_ver};]"

    if app == "Instagram":
        ig_ver = random.choice(_merge_lists(IG_VERSIONS, custom_versions or []))
        dpi = random.choice(DEVICE_DPI)
        res = random.choice(RESOLUTIONS)
        build_id = str(random.randint(900000000, 2000000000))
        return f"Mozilla/5.0 (Linux; Android {android_ver}; {device} Build/{build}; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/{ver} Mobile Safari/537.36 Instagram {ig_ver} Android ({android_ver}/{android_ver}; {dpi}dpi; {res}; {manufacturer}; {device}; {codename}; qcom; {locale}; {build_id}; IABMV/1)"

    if app == "Twitter":
        return f"Mozilla/5.0 (Linux; Android {android_ver}; {device} Build/{build}; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/{ver} Mobile Safari/537.36 Twitter/10.61.0-release.0"

    if app == "LinkedIn":
        return f"Mozilla/5.0 (Linux; Android {android_ver}; {device} Build/{build}; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/{ver} Mobile Safari/537.36 LinkedIn/4.1.998"

    if app == "Snapchat":
        return f"Mozilla/5.0 (Linux; Android {android_ver}; {device} Build/{build}; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/{ver} Mobile Safari/537.36 Snapchat/13.31.0.41"

    if app == "TikTok":
        return f"Mozilla/5.0 (Linux; Android {android_ver}; {device} Build/{build}; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/{ver} Mobile Safari/537.36 TikTok/39.2.3"

    if app == "Youtube":
        return f"Mozilla/5.0 (Linux; Android {android_ver}; {device} Build/{build}; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/{ver} Mobile Safari/537.36 YouTube/20.49.100"

    return _generate_android_ua(chrome_ver=ver)


def _generate_one(os_type, browser, inapp, country, chrome_ver, edge_ver, ff_ver, custom_builds=None, custom_versions=None):
    if browser == "None":
        browser = "Chrome"
    if inapp and inapp != "None":
        return _generate_inapp_ua(inapp, os_type=os_type, chrome_ver=chrome_ver, country=country, custom_builds=custom_builds, custom_versions=custom_versions)
    if os_type == "Android":
        return _generate_android_ua(chrome_ver=chrome_ver)
    if os_type == "iPhone":
        return _generate_iphone_ua()
    if os_type == "iPad":
        return _generate_ipad_ua()
    if os_type == "Windows":
        return _generate_windows_ua(browser, chrome_ver=chrome_ver, edge_ver=edge_ver, firefox_ver=ff_ver, custom_builds=custom_builds)
    if os_type == "macOS":
        return _generate_macos_ua(browser, chrome_ver=chrome_ver, edge_ver=edge_ver, firefox_ver=ff_ver)
    return _generate_android_ua(chrome_ver=chrome_ver)


def generate_user_agents(os_types, browsers, inapps, countries, quantity, random_all=False, custom_builds=None, custom_versions=None):
    os_list = os_types if isinstance(os_types, list) else [os_types]
    browser_list = browsers if isinstance(browsers, list) else [browsers]
    inapp_list = inapps if isinstance(inapps, list) else [inapps]
    country_list = countries if isinstance(countries, list) else [countries]

    results = []

    for _ in range(quantity):
        if random_all:
            r_os = random.choice(OS_OPTIONS)
            if r_os in ("iPhone", "iPad"):
                r_browser = "Safari"
                r_inapp = "None"
            else:
                r_browser = random.choice([b for b in BROWSER_OPTIONS if b != "None"])
                if random.random() > 0.5:
                    r_inapp = "None"
                else:
                    r_inapp = random.choice(INAPP_OPTIONS[1:])
            r_country = random.choice(COUNTRY_OPTIONS)
        else:
            r_os = random.choice(os_list)
            r_browser = random.choice(browser_list)
            r_inapp = random.choice(inapp_list)
            r_country = random.choice(country_list)
            if r_inapp != "None" and r_os in ("iPhone", "iPad"):
                if r_inapp != "Facebook":
                    r_inapp = "None"
                    r_browser = "Safari"

        chrome_ver = random.choice(_merge_lists(CHROME_VERSIONS, custom_versions or []))
        edge_ver = random.choice(_merge_lists(EDGE_VERSIONS, custom_versions or []))
        ff_ver = random.choice(_merge_lists(FIREFOX_VERSIONS, custom_versions or []))

        ua = _generate_one(r_os, r_browser, r_inapp, r_country, chrome_ver, edge_ver, ff_ver, custom_builds, custom_versions)
        results.append(ua)

    return results
