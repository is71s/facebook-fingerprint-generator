"""
Facebook Fingerprint Generator
Advanced Facebook device fingerprint generator with realistic profiles
"""

import random
import uuid
import hashlib
import time
from datetime import datetime
from typing import Dict, List, Tuple, Optional


class DeviceProfile:
    """Device profile with realistic specifications"""

    def __init__(
        self,
        model: str,
        brand: str,
        processor: str,
        architecture: str,
        resolution: Tuple[int, int],
        density: float,
        ram_options: List[int],
        storage_options: List[int],
        battery: int,
        android_versions: List[str],
        tac_prefix: str,
        build_codename: str,
    ):
        self.model = model
        self.brand = brand
        self.processor = processor
        self.architecture = architecture
        self.resolution = resolution
        self.density = density
        self.ram_options = ram_options
        self.storage_options = storage_options
        self.battery = battery
        self.android_versions = android_versions
        self.tac_prefix = tac_prefix
        self.build_codename = build_codename

    def get_sdk(self, android_version: str) -> int:
        """Get SDK level for Android version"""
        sdk_mapping = {"10": 29, "11": 30, "12": 31, "13": 33, "14": 34, "15": 35}
        return sdk_mapping.get(android_version, 34)


class RegionProfile:
    """Region profile with localization data"""

    def __init__(
        self,
        country: str,
        language: str,
        carriers: List[str],
        timezone: str,
        popular_brands: List[str],
    ):
        self.country = country
        self.language = language
        self.carriers = carriers
        self.timezone = timezone
        self.popular_brands = popular_brands


class FacebookFingerprintGenerator:
    """Generate realistic Facebook device fingerprints"""

    def __init__(self):
        self._init_device_profiles()
        self._init_regions()
        self._init_facebook_data()
        self._init_build_mapping()

    def _init_device_profiles(self):
        """Initialize device profiles with realistic specifications"""
        self.device_profiles: Dict[str, DeviceProfile] = {
            "SM-S928B": DeviceProfile(
                model="SM-S928B",
                brand="samsung",
                processor="exynos2400",
                architecture="arm64-v8a",
                resolution=(1440, 3200),
                density=3.5,
                ram_options=[12, 16],
                storage_options=[256, 512, 1024],
                battery=5000,
                android_versions=["14"],
                tac_prefix="35123456",
                build_codename="dm3q",
            ),
            "SM-S918B": DeviceProfile(
                model="SM-S918B",
                brand="samsung",
                processor="snapdragon8gen2",
                architecture="arm64-v8a",
                resolution=(1440, 3200),
                density=3.5,
                ram_options=[8, 12],
                storage_options=[256, 512],
                battery=5000,
                android_versions=["13", "14"],
                tac_prefix="35234567",
                build_codename="dm3q",
            ),
            "SM-S911B": DeviceProfile(
                model="SM-S911B",
                brand="samsung",
                processor="snapdragon8gen2",
                architecture="arm64-v8a",
                resolution=(1080, 2400),
                density=2.75,
                ram_options=[8],
                storage_options=[128, 256],
                battery=4700,
                android_versions=["13", "14"],
                tac_prefix="35234568",
                build_codename="dm3q",
            ),
            "SM-A556B": DeviceProfile(
                model="SM-A556B",
                brand="samsung",
                processor="exynos1480",
                architecture="arm64-v8a",
                resolution=(1080, 2340),
                density=2.5,
                ram_options=[6, 8],
                storage_options=[128, 256],
                battery=5000,
                android_versions=["14"],
                tac_prefix="35345678",
                build_codename="a55x",
            ),
            "SM-A546B": DeviceProfile(
                model="SM-A546B",
                brand="samsung",
                processor="exynos1380",
                architecture="arm64-v8a",
                resolution=(1080, 2340),
                density=2.5,
                ram_options=[6, 8],
                storage_options=[128, 256],
                battery=5000,
                android_versions=["13", "14"],
                tac_prefix="35345679",
                build_codename="a54x",
            ),
            "SM-A336B": DeviceProfile(
                model="SM-A336B",
                brand="samsung",
                processor="exynos1280",
                architecture="arm64-v8a",
                resolution=(1080, 2400),
                density=2.5,
                ram_options=[4, 6],
                storage_options=[64, 128],
                battery=5000,
                android_versions=["12", "13"],
                tac_prefix="35456789",
                build_codename="a33x",
            ),
            "23127PN0CG": DeviceProfile(
                model="23127PN0CG",
                brand="xiaomi",
                processor="snapdragon8gen3",
                architecture="arm64-v8a",
                resolution=(1220, 2712),
                density=3.0,
                ram_options=[12, 16],
                storage_options=[256, 512, 1024],
                battery=5000,
                android_versions=["14"],
                tac_prefix="35678901",
                build_codename="thor",
            ),
            "2211133G": DeviceProfile(
                model="2211133G",
                brand="xiaomi",
                processor="snapdragon8gen2",
                architecture="arm64-v8a",
                resolution=(1440, 3200),
                density=3.5,
                ram_options=[8, 12],
                storage_options=[256, 512],
                battery=5000,
                android_versions=["13", "14"],
                tac_prefix="35678902",
                build_codename="kaili",
            ),
            "M2012K11G": DeviceProfile(
                model="M2012K11G",
                brand="xiaomi",
                processor="snapdragon888",
                architecture="arm64-v8a",
                resolution=(1080, 2400),
                density=2.75,
                ram_options=[8],
                storage_options=[128, 256],
                battery=4600,
                android_versions=["11", "12"],
                tac_prefix="35789012",
                build_codename="alioth",
            ),
            "CPH2583": DeviceProfile(
                model="CPH2583",
                brand="oneplus",
                processor="snapdragon8gen3",
                architecture="arm64-v8a",
                resolution=(1440, 3216),
                density=3.5,
                ram_options=[12, 16],
                storage_options=[256, 512],
                battery=5400,
                android_versions=["14"],
                tac_prefix="35890123",
                build_codename="cph2583",
            ),
            "NE2213": DeviceProfile(
                model="NE2213",
                brand="oneplus",
                processor="snapdragon8gen1",
                architecture="arm64-v8a",
                resolution=(1080, 2412),
                density=2.75,
                ram_options=[8, 12],
                storage_options=[128, 256],
                battery=5000,
                android_versions=["12", "13"],
                tac_prefix="35890124",
                build_codename="ne2213",
            ),
            "Pixel 9 Pro": DeviceProfile(
                model="Pixel 9 Pro",
                brand="google",
                processor="tensor_g4",
                architecture="arm64-v8a",
                resolution=(1344, 2992),
                density=3.0,
                ram_options=[16],
                storage_options=[128, 256, 512],
                battery=5050,
                android_versions=["15"],
                tac_prefix="35123457",
                build_codename="caiman",
            ),
            "Pixel 8 Pro": DeviceProfile(
                model="Pixel 8 Pro",
                brand="google",
                processor="tensor_g3",
                architecture="arm64-v8a",
                resolution=(1344, 2992),
                density=3.0,
                ram_options=[12],
                storage_options=[128, 256, 512],
                battery=5050,
                android_versions=["14"],
                tac_prefix="35123458",
                build_codename="husky",
            ),
            "Pixel 7 Pro": DeviceProfile(
                model="Pixel 7 Pro",
                brand="google",
                processor="tensor_g2",
                architecture="arm64-v8a",
                resolution=(1440, 3120),
                density=2.75,
                ram_options=[12],
                storage_options=[128, 256],
                battery=5000,
                android_versions=["13", "14"],
                tac_prefix="35123459",
                build_codename="cheetah",
            ),
            "CPH2609": DeviceProfile(
                model="CPH2609",
                brand="oppo",
                processor="dimensity9300",
                architecture="arm64-v8a",
                resolution=(1264, 2780),
                density=3.0,
                ram_options=[12, 16],
                storage_options=[256, 512],
                battery=5000,
                android_versions=["14"],
                tac_prefix="35245678",
                build_codename="cph2609",
            ),
            "RMX3841": DeviceProfile(
                model="RMX3841",
                brand="realme",
                processor="snapdragon8gen3",
                architecture="arm64-v8a",
                resolution=(1264, 2780),
                density=3.0,
                ram_options=[12, 16],
                storage_options=[256, 512],
                battery=5400,
                android_versions=["14"],
                tac_prefix="35467890",
                build_codename="rmx3841",
            ),
        }

    def _init_regions(self):
        """Initialize region profiles"""
        self.regions: Dict[str, RegionProfile] = {
            "usa": RegionProfile(
                "usa",
                "en_US",
                ["T-Mobile", "Verizon", "AT&T"],
                "UTC-5",
                ["samsung", "google", "oneplus"],
            ),
            "uk": RegionProfile(
                "uk",
                "en_GB",
                ["EE", "Vodafone", "O2"],
                "UTC+0",
                ["samsung", "google", "xiaomi"],
            ),
            "egypt": RegionProfile(
                "egypt",
                "ar_EG",
                ["WE", "Vodafone", "Orange", "Etisalat"],
                "UTC+2",
                ["samsung", "xiaomi", "oppo"],
            ),
            "saudi": RegionProfile(
                "saudi",
                "ar_SA",
                ["STC", "Mobily", "Zain"],
                "UTC+3",
                ["samsung", "xiaomi", "oneplus"],
            ),
            "uae": RegionProfile(
                "uae",
                "ar_AE",
                ["Etisalat", "du"],
                "UTC+4",
                ["samsung", "xiaomi", "google"],
            ),
            "iraq": RegionProfile(
                "iraq",
                "ar_IQ",
                ["Zain", "Asiacell", "Korek"],
                "UTC+3",
                ["samsung", "xiaomi", "realme"],
            ),
            "india": RegionProfile(
                "india",
                "hi_IN",
                ["Jio", "Airtel", "Vi"],
                "UTC+5:30",
                ["xiaomi", "samsung", "oneplus"],
            ),
            "france": RegionProfile(
                "france",
                "fr_FR",
                ["Orange", "SFR", "Bouygues"],
                "UTC+1",
                ["samsung", "xiaomi", "google"],
            ),
            "germany": RegionProfile(
                "germany",
                "de_DE",
                ["Deutsche Telekom", "Vodafone", "O2"],
                "UTC+1",
                ["samsung", "google", "xiaomi"],
            ),
            "turkey": RegionProfile(
                "turkey",
                "tr_TR",
                ["Turkcell", "Vodafone", "Turk Telekom"],
                "UTC+3",
                ["samsung", "xiaomi", "oppo"],
            ),
        }

    def _init_facebook_data(self):
        """Initialize Facebook app versions and other data"""
        self.fb_app_versions = [
            "470.0.0.35.115",
            "469.0.0.34.112",
            "468.0.0.33.110",
            "467.0.0.32.108",
            "466.0.0.31.106",
            "465.0.0.30.104",
        ]

        self.fb_build_versions = [
            "612345678",
            "601234567",
            "598765432",
            "587654321",
            "576543210",
        ]

        self.connection_types = ["WiFi", "5G", "LTE"]
        self.battery_levels = list(range(20, 101))
        self.volume_levels = list(range(30, 101))
        self.brightness_levels = list(range(30, 101))

    def _init_build_mapping(self):
        """Initialize Android build ID mapping"""
        self.android_build_map = {
            "15": ["AP3A.240905.001", "AP4A.241205.001"],
            "14": ["AP2A.240605.001", "UP1A.231005.007", "UP1A.231105.003"],
            "13": ["TP1A.221005.002", "TP1A.221105.001"],
            "12": ["SP2A.220505.002", "SP1A.210812.016"],
            "11": ["RP1A.201005.001", "RQ3A.211001.001"],
        }

    def _get_random_device_by_region(self, region: RegionProfile) -> DeviceProfile:
        """Get random device popular in the region"""
        available = [
            d for d in self.device_profiles.values() if d.brand in region.popular_brands
        ]
        if not available:
            return random.choice(list(self.device_profiles.values()))
        return random.choice(available)

    def _get_random_region(self) -> RegionProfile:
        """Get random region"""
        return random.choice(list(self.regions.values()))

    def _generate_android_id(self) -> str:
        """Generate realistic Android ID (16 hex characters)"""
        return "".join(random.choices("0123456789abcdef", k=16))

    def _generate_serial_number(self, device: DeviceProfile) -> str:
        """Generate realistic serial number based on device brand"""
        patterns = {
            "samsung": lambda: f'R{random.choice(["5","8"])}{random.randint(100000, 999999)}',
            "xiaomi": lambda: f'{random.choice(["M","2"])}{random.randint(100000, 999999)}{random.choice(["G","C"])}',
            "oneplus": lambda: f'OP{random.randint(100000, 999999)}',
            "google": lambda: f'{random.choice(["G","P"])}{random.randint(100000, 999999)}',
            "oppo": lambda: f'OPPO{random.randint(100000, 999999)}',
            "realme": lambda: f'R{random.randint(100000, 999999)}',
        }
        pattern = patterns.get(
            device.brand,
            lambda: f'{device.brand[:2].upper()}{random.randint(100000, 999999)}',
        )
        return pattern()

    def _generate_device_id(self, android_id: str, serial: str) -> str:
        """Generate deterministic device ID from Android ID and serial"""
        raw = f"{android_id}_{serial}"
        return hashlib.sha256(raw.encode()).digest()[:8].hex().upper()

    def _generate_advertising_id(self) -> str:
        """Generate realistic advertising ID"""
        return str(uuid.uuid4()).upper()

    def _generate_imei(self, device: DeviceProfile) -> str:
        """Generate valid IMEI with Luhn algorithm"""
        tac = device.tac_prefix
        serial = "".join([str(random.randint(0, 9)) for _ in range(6)])
        imei_without_check = tac + serial

        total = 0
        for i, digit in enumerate(reversed(imei_without_check)):
            n = int(digit)
            if i % 2 == 1:
                n *= 2
                if n > 9:
                    n = n % 10 + 1
            total += n

        check = (10 - (total % 10)) % 10
        return imei_without_check + str(check)

    def _generate_build_fingerprint(
        self, device: DeviceProfile, android_version: str
    ) -> str:
        """Generate realistic build fingerprint"""
        build_id = random.choice(
            self.android_build_map.get(android_version, self.android_build_map["14"])
        )
        build_number = (
            f"{device.model.upper()}"
            f"{random.choice(['XXS', 'XSS', 'SXS'])}"
            f"{random.randint(1, 9)}"
            f"{random.choice(['A', 'B', 'C'])}"
            f"{random.randint(1, 9)}"
            f"{random.choice(['W', 'M', 'J'])}"
        )
        return (
            f"{device.brand}/{device.build_codename}/{device.model}:"
            f"{android_version}/{build_id}/{build_number}:user/release-keys"
        )

    def _generate_facebook_ua(
        self,
        device: DeviceProfile,
        android_version: str,
        region: RegionProfile,
        carrier: str,
    ) -> str:
        """Generate realistic Facebook User Agent"""
        app_version = random.choice(self.fb_app_versions)
        build_version = random.choice(self.fb_build_versions)
        screen = (
            f"density={device.density},"
            f"width={device.resolution[0]},"
            f"height={device.resolution[1]}"
        )

        optional = ""
        if random.random() < 0.25:
            optional = f";FBOP/{random.randint(1, 5)}"
        if random.random() < 0.15:
            optional += f";FBSS/{random.randint(1, 3)}"

        return (
            f"[FBAN/FB4A;FBAV/{app_version};FBPN/com.facebook.katana;"
            f"FBLC/{region.language};FBBV/{build_version};"
            f"FBCR/{carrier};FBMF/{device.brand};FBBD/{device.brand};"
            f"FBDV/{device.model};FBSV/{android_version};"
            f"FBCA/{device.architecture};FBDM/{{{screen}}}{optional};"
            f"FB_FW/1;FBRV/0;]"
        )

    def _add_natural_noise(self, fingerprint: Dict) -> Dict:
        """Add natural noise to simulate real device behavior"""
        if random.random() < 0.08:
            fingerprint["battery_level"] = 100
            fingerprint["is_charging"] = False
        if random.random() < 0.05 and fingerprint["battery_level"] > 5:
            fingerprint["battery_level"] = random.randint(0, 10)
        if random.random() < 0.1:
            fingerprint["volume"] = random.randint(0, 15)
        return fingerprint

    def generate_fingerprint(
        self, region: Optional[str] = None, device_model: Optional[str] = None
    ) -> Dict:
        """Generate a complete device fingerprint"""
        if device_model and device_model in self.device_profiles:
            device = self.device_profiles[device_model]
        else:
            if region and region in self.regions:
                region_profile = self.regions[region]
                device = self._get_random_device_by_region(region_profile)
            else:
                device = random.choice(list(self.device_profiles.values()))

        if region and region in self.regions:
            region_profile = self.regions[region]
        else:
            region_profile = self._get_random_region()

        android_version = random.choice(device.android_versions)
        sdk = device.get_sdk(android_version)

        android_id = self._generate_android_id()
        serial = self._generate_serial_number(device)
        device_id = self._generate_device_id(android_id, serial)
        imei = self._generate_imei(device)
        advertising_id = self._generate_advertising_id()

        ram = random.choice(device.ram_options)
        storage = random.choice(device.storage_options)

        selected_carrier = random.choice(region_profile.carriers)
        fb_ua = self._generate_facebook_ua(
            device, android_version, region_profile, selected_carrier
        )
        build_fingerprint = self._generate_build_fingerprint(device, android_version)

        fingerprint = {
            "manufacturer": device.brand.capitalize(),
            "brand": device.brand.capitalize(),
            "model": device.model,
            "android_version": android_version,
            "sdk_int": sdk,
            "screen_width": device.resolution[0],
            "screen_height": device.resolution[1],
            "screen_density": device.density,
            "processor": device.processor,
            "architecture": device.architecture,
            "ram": ram,
            "storage": storage,
            "battery": device.battery,
            "user_agent_facebook": fb_ua,
            "device_id": device_id,
            "advertising_id": advertising_id,
            "android_id": android_id,
            "serial_number": serial,
            "imei": imei,
            "build_fingerprint": build_fingerprint,
            "language": region_profile.language,
            "timezone": region_profile.timezone,
            "carrier": selected_carrier,
            "connection_type": random.choice(self.connection_types),
            "is_charging": random.choice([True, False]),
            "battery_level": random.choice(self.battery_levels),
            "volume": random.choice(self.volume_levels),
            "brightness": random.choice(self.brightness_levels),
            "timestamp": int(time.time()),
            "date": datetime.now().isoformat(),
            "region": region_profile.country,
        }

        return self._add_natural_noise(fingerprint)

    def generate_multiple_fingerprints(self, count: int = 10) -> List[Dict]:
        """Generate multiple unique fingerprints"""
        return [self.generate_fingerprint() for _ in range(count)]

    def get_device_list(self) -> List[str]:
        """Get list of available device models"""
        return list(self.device_profiles.keys())

    def get_regions_list(self) -> List[str]:
        """Get list of available regions"""
        return list(self.regions.keys())


__version__ = "1.0.0"
__all__ = [
    "FacebookFingerprintGenerator",
    "DeviceProfile",
    "RegionProfile",
    "__version__",
]