"""Constants for DomoLink Camera integration."""

DOMAIN = "domolink_camera"
NAME = "DomoLink Camera"
VERSION = "1.8.3"

CONF_SHOW_SIDEBAR_PANEL = "show_sidebar_panel"
DEFAULT_SHOW_SIDEBAR_PANEL = True

# Storage
STORAGE_KEY = "domolink_camera_data"
STORAGE_VERSION = 1

# Supported camera drivers
DRIVER_ARLO_CLOUD = "arlo_cloud"
DRIVER_TUYA_HYBRID = "tuya_hybrid"
DRIVER_REOLINK_HYBRID = "reolink_hybrid"
DRIVER_EZVIZ_HYBRID = "ezviz_hybrid"
DRIVER_BLINK_HYBRID = "blink_hybrid"
DRIVER_YSXLITE_PPPP = "ysxlite_pppp"
DRIVER_GENERIC_RTSP = "generic_rtsp"
DRIVER_GENERIC_MJPEG = "generic_mjpeg"
DRIVER_HA_PROXY = "ha_proxy"

HYBRID_PROXY_DRIVERS = (
    DRIVER_HA_PROXY,
    DRIVER_TUYA_HYBRID,
    DRIVER_REOLINK_HYBRID,
    DRIVER_EZVIZ_HYBRID,
    DRIVER_BLINK_HYBRID,
)

SUPPORTED_DRIVERS = {
    DRIVER_ARLO_CLOUD: "Arlo Cloud Direct (Caméras & Sonnettes Arlo)",
    DRIVER_TUYA_HYBRID: "Tuya / Tuya OEM Hybride (Local LAN + Fallback Cloud)",
    DRIVER_REOLINK_HYBRID: "Reolink Hybride (RTSP/FLV Local + Fallback HA)",
    DRIVER_EZVIZ_HYBRID: "Ezviz Hybride (RTSP Local + Fallback HA)",
    DRIVER_BLINK_HYBRID: "Blink Hybride (Économie Batterie + Fallback Cloud)",
    DRIVER_YSXLITE_PPPP: "YsxLite / A9 / PPPP (Wi-Fi Mini Cam)",
    DRIVER_GENERIC_RTSP: "RTSP / ONVIF (Standard IP Camera)",
    DRIVER_GENERIC_MJPEG: "MJPEG / HTTP (Webcam & ESP32-CAM)",
    DRIVER_HA_PROXY: "Passerelle Home Assistant (Xiaomi, ONVIF, Universel...)",
}

# Network defaults
DEFAULT_PPPP_DISCOVERY_PORT = 32108
DEFAULT_RTSP_PORT = 554
DEFAULT_HTTP_PORT = 80
DEFAULT_SNAPSHOT_INTERVAL = 10  # seconds between snapshot updates in thumbnail mode
DEFAULT_STREAM_FPS = 15
MAX_UDP_FRAME_BUFFER = 524288  # 512 KiB max buffer for UDP JPEG reassembly

# PPPP Packet Magic Headers
PPPP_MAGIC = b"PPPP"
ILNK_MAGIC = b"\x4c\x4e\x4b\x01"

# YsxLite / iLnk PPPP Binary Command IDs (Extracted from APK reverse engineering)
PPPP_CMD_LIVE_VIDEO_START = 0x0001
PPPP_CMD_LIVE_VIDEO_STOP = 0x0002
PPPP_CMD_LIVE_AUDIO_START = 0x0003
PPPP_CMD_LIVE_AUDIO_STOP = 0x0004
PPPP_CMD_SNAPSHOT_GET = 0x0005
PPPP_CMD_IRCUT_ONOFF = 0x0006
PPPP_CMD_SYSTEM_REBOOT = 0x0007
PPPP_CMD_WIFI_SET = 0x0008
PPPP_CMD_DEV_SEARCH = 0x0009

# Known Camera Access Point keywords matched with wildcards (*keyword*) and P2P UID regex
CAMERA_AP_KEYWORDS = (
    "BAT",
    "TBAT",
    "AYS",
    "ACCQ",
    "BCCQ",
    "CCCQ",
    "DG",
    "XY",
    "A9",
    "X5",
    "IPC",
    "CLOUDCAM",
    "V380",
    "MC",
    "PTZ",
    "Q6",
    "HD",
    "ILNK",
    "YSX",
    "CAM",
    "BELL",
    "CARE",
    "SONOFF",
)

# Domestic router and ISP networks excluded from camera AP detection
CAMERA_AP_EXCLUDE = (
    "FREEBOX",
    "LIVEBOX",
    "BBOX",
    "SFR",
    "ORANGE",
    "NETGEAR",
    "TP-LINK",
    "ASUS",
    "ORBI",
    "DECO",
    "SOCRATE",
    "BOUYGUES",
)

# Backward-compatibility alias containing both stripped keywords and legacy dashed prefixes
CAMERA_AP_SSID_PREFIXES = CAMERA_AP_KEYWORDS + (
    "AYS-",
    "ACCQ-",
    "BCCQ-",
    "CCCQ-",
    "A9-",
    "X5-",
    "PTZ-",
    "BAT-",
    "TBAT-",
)

# P2P UID Regex pattern for camera APs (e.g., TBAT652718GRDCE, AYS-123456-ABCDE, ACCQ-998877)
CAMERA_AP_UID_REGEX = r"^[A-Z]{3,6}[-_]?\d{5,8}[-_]?[A-Z]{3,6}$"

# Camera Statuses
STATUS_ONLINE = "online"
STATUS_OFFLINE = "offline"
STATUS_CONNECTING = "connecting"
STATUS_STREAMING = "streaming"
STATUS_PAIRING = "pairing"

# Default Camera Icons and Entity Types allowed for bottom banner
ALLOWED_ENTITY_DOMAINS = [
    "switch",
    "light",
    "binary_sensor",
    "sensor",
    "cover",
    "lock",
    "fan",
    "climate",
]

# WebSocket API Types
WS_TYPE_GET_CAMERAS = "domolink_camera/get_cameras"
WS_TYPE_SAVE_LAYOUT = "domolink_camera/save_layout"
WS_TYPE_SAVE_CAMERA = "domolink_camera/save_camera"
WS_TYPE_DELETE_CAMERA = "domolink_camera/delete_camera"
WS_TYPE_START_PAIRING = "domolink_camera/start_pairing"
WS_TYPE_STOP_PAIRING = "domolink_camera/stop_pairing"
WS_TYPE_PAIR_STATUS = "domolink_camera/pair_status"
WS_TYPE_SCAN_WIFI_APS = "domolink_camera/scan_wifi_aps"
WS_TYPE_SCAN_LOCAL = "domolink_camera/scan_local"
WS_TYPE_GET_ENTITIES = "domolink_camera/get_entities"
WS_TYPE_TRIGGER_LIVE = "domolink_camera/trigger_live"
WS_TYPE_SET_IR = "domolink_camera/set_ir"
WS_TYPE_REBOOT = "domolink_camera/reboot"
WS_TYPE_DETECT_BOX = "domolink_camera/detect_box"
WS_TYPE_GET_TV_CHANNELS = "domolink_camera/get_tv_channels"
WS_TYPE_GET_TV_STREAM = "domolink_camera/get_tv_stream"
WS_TYPE_PIN_TV_CAMERA = "domolink_camera/pin_tv_camera"
WS_TYPE_GET_ARLO_ACCOUNTS = f"{DOMAIN}/get_arlo_accounts"
WS_TYPE_ARLO_START_LOGIN = f"{DOMAIN}/arlo_start_login"
WS_TYPE_ARLO_REQUEST_2FA = f"{DOMAIN}/arlo_request_2fa"
WS_TYPE_ARLO_VERIFY_2FA = f"{DOMAIN}/arlo_verify_2fa"
WS_TYPE_ARLO_SAVE_TOKEN = f"{DOMAIN}/arlo_save_token"
WS_TYPE_ARLO_SYNC_ACCOUNT = f"{DOMAIN}/arlo_sync_account"
WS_TYPE_ARLO_DELETE_ACCOUNT = f"{DOMAIN}/arlo_delete_account"
WS_TYPE_GET_PROVIDER_ACCOUNTS = f"{DOMAIN}/get_provider_accounts"
WS_TYPE_PROVIDER_LOGIN = f"{DOMAIN}/provider_login"
WS_TYPE_PROVIDER_VERIFY_2FA = f"{DOMAIN}/provider_verify_2fa"
WS_TYPE_PROVIDER_SYNC_ACCOUNT = f"{DOMAIN}/provider_sync_account"
WS_TYPE_PROVIDER_DELETE_ACCOUNT = f"{DOMAIN}/provider_delete_account"
