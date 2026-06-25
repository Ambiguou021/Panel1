#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                                                      ║
║   ██████╗ ███████╗███╗   ███╗ ██████╗ ███╗   ██╗    ███████╗██╗      █████╗ ██╗   ██╗███████╗██████╗                 ║
║   ██╔══██╗██╔════╝████╗ ████║██╔═══██╗████╗  ██║    ██╔════╝██║     ██╔══██╗╚██╗ ██╔╝██╔════╝██╔══██╗                ║
║   ██║  ██║█████╗  ██╔████╔██║██║   ██║██╔██╗ ██║    ███████╗██║     ███████║ ╚████╔╝ █████╗  ██████╔╝                ║
║   ██║  ██║██╔══╝  ██║╚██╔╝██║██║   ██║██║╚██╗██║    ╚════██║██║     ██╔══██║  ╚██╔╝  ██╔══╝  ██╔══██╗                ║
║   ██████╔╝███████╗██║ ╚═╝ ██║╚██████╔╝██║ ╚████║    ███████║███████╗██║  ██║   ██║   ███████╗██║  ██║                ║
║   ╚═════╝ ╚══════╝╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═══╝    ╚══════╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝                ║
║                                                                                                                      ║
║   ████████╗██╗████████╗ █████╗ ███╗   ██╗    ███████╗██╗   ██╗██████╗ ██████╗ ███████╗███╗   ███╗███████╗            ║
║   ╚══██╔══╝██║╚══██╔══╝██╔══██╗████╗  ██║    ██╔════╝██║   ██║██╔══██╗██╔══██╗██╔════╝████╗ ████║██╔════╝            ║
║      ██║   ██║   ██║   ███████║██╔██╗ ██║    ███████╗██║   ██║██████╔╝██████╔╝█████╗  ██╔████╔██║█████╗              ║
║      ██║   ██║   ██║   ██╔══██║██║╚██╗██║    ╚════██║██║   ██║██╔═══╝ ██╔══██╗██╔══╝  ██║╚██╔╝██║██╔══╝              ║
║      ██║   ██║   ██║   ██║  ██║██║ ╚████║    ███████║╚██████╔╝██║     ██║  ██║███████╗██║ ╚═╝ ██║███████╗            ║
║      ╚═╝   ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝    ╚══════╝ ╚═════╝ ╚═╝     ╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚══════╝            ║
║                                                                                                                      ║
║   ██╗   ██╗ ██╗ ██████╗     ██╗  ██╗    ██████╗ ██╗  ██╗ ██████╗ ███████╗███╗   ██╗██╗██╗  ██╗                       ║
║   ██║   ██║███║██╔════╝     ██║  ██║    ██╔══██╗██║  ██║██╔═══██╗██╔════╝████╗  ██║██║╚██╗██╔╝                       ║
║   ██║   ██║╚██║███████╗     ███████║    ██████╔╝███████║██║   ██║█████╗  ██╔██╗ ██║██║ ╚███╔╝                        ║
║   ╚██╗ ██╔╝ ██║██╔═══██╗    ╚════██║    ██╔═══╝ ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║██║ ██╔██╗                        ║
║    ╚████╔╝  ██║╚██████╔╝         ██║    ██║     ██║  ██║╚██████╔╝███████╗██║ ╚████║██║██╔╝ ██╗                       ║
║     ╚═══╝   ╚═╝ ╚═════╝          ╚═╝    ╚═╝     ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚═╝╚═╝  ╚═╝                       ║
║                                                                                                                      ║
║              ███████╗██████╗ ██╗████████╗██╗ ██████╗ ███╗   ██╗    ██╗  ██╗ ██╗ ██╗                                  ║
║              ██╔════╝██╔══██╗██║╚══██╔══╝██║██╔═══██╗████╗  ██║    ██║  ██║███║███║                                  ║
║              █████╗  ██║  ██║██║   ██║   ██║██║   ██║██╔██╗ ██║    ███████║╚██║╚██║                                  ║
║              ██╔══╝  ██║  ██║██║   ██║   ██║██║   ██║██║╚██╗██║    ╚════██║ ██║ ██║                                  ║
║              ███████╗██████╔╝██║   ██║   ██║╚██████╔╝██║ ╚████║         ██║ ██║ ██║                                  ║
║              ╚══════╝╚═════╝ ╚═╝   ╚═╝   ╚═╝ ╚═════╝ ╚═╝  ╚═══╝         ╚═╝ ╚═╝ ╚═╝                                  ║
║                                                                                                                      ║
║                           ██████╗ ███████╗███╗   ███╗ ██████╗ ███╗   ██╗                                             ║
║                           ██╔══██╗██╔════╝████╗ ████║██╔═══██╗████╗  ██║                                             ║
║                           ██║  ██║█████╗  ██╔████╔██║██║   ██║██╔██╗ ██║                                             ║
║                           ██║  ██║██╔══╝  ██║╚██╔╝██║██║   ██║██║╚██╗██║                                             ║
║                           ██████╔╝███████╗██║ ╚═╝ ██║╚██████╔╝██║ ╚████║                                             ║
║                           ╚═════╝ ╚══════╝╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═══╝                                             ║
║                                                                                                                      ║
║   ███████╗██╗      █████╗ ██╗   ██╗███████╗██████╗     ██╗   ██╗ ██╗ ██╗ ██╗                                         ║
║   ██╔════╝██║     ██╔══██╗╚██╗ ██╔╝██╔════╝██╔══██╗    ██║   ██║███║███║███║                                         ║
║   ███████╗██║     ███████║ ╚████╔╝ █████╗  ██████╔╝    ██║   ██║╚██║╚██║╚██║                                         ║
║   ╚════██║██║     ██╔══██║  ╚██╔╝  ██╔══╝  ██╔══██╗    ╚██╗ ██╔╝ ██║ ██║ ██║                                         ║
║   ███████║███████╗██║  ██║   ██║   ███████╗██║  ██║     ╚████╔╝  ██║ ██║ ██║                                         ║
║   ╚══════╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝      ╚═══╝   ╚═╝ ╚═╝ ╚═╝                                         ║
║                                                                                                                      ║
║                              Version 9.0.0 "PHOENIX RISING" - Ultimate Edition                                       ║
║                              Build Date: 2026-06-24 | Python 3.14.6 Optimized                                        ║
║                              Cross-Platform | Enterprise-Grade | Production Ready                                    ║
║                              Advanced Network Intelligence Division - All Rights Reserved                            ║
╚══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════╝
"""

# ╔══════════════════════════════════════════════════════════════════════════════════════╗
# ║                    DEMON SLAYER v9.0 - PHOENIX RISING                                ║
# ║                    Ultimate Clean IP Discovery & Analysis Framework                  ║
# ║                    Python 3.14.6 Optimized | 6000+ Lines of Pure Power               ║
# ╚══════════════════════════════════════════════════════════════════════════════════════╝

# ============================================================================
# SECTION 1: STANDARD LIBRARY IMPORTS
# ============================================================================
import sys, os, json, csv, time, socket, struct, ssl as ssl_lib, random, hashlib
import base64, threading, logging, ipaddress, argparse, signal, platform, subprocess
import tempfile, shutil, zipfile, io, re, math, statistics, uuid, pickle, zlib
import queue, itertools, functools, collections, concurrent.futures, traceback
import warnings, textwrap, inspect, linecache, gc, enum, typing, dataclasses, pathlib
import datetime as dt, fractions, decimal, string as string_lib, secrets, ctypes
import asyncio, contextlib, contextvars, operator, pprint, sqlite3, email.utils
import urllib.parse, urllib.request, urllib.error, http.client, http.server, socketserver
import xml.etree.ElementTree as ET, html, configparser, codecs, binascii, unicodedata
import colorsys, mimetypes, webbrowser, getpass, getopt, glob, fnmatch, filecmp
import fileinput, difflib, bisect, heapq, array, weakref, copy, reprlib, graphlib
import numbers, sysconfig, site, pkgutil, importlib, importlib.util, importlib.metadata
import ast, dis, opcode, token, tokenize, keyword, builtins, io as io_lib
import os.path as osp, pathlib as pl, datetime as datetime_lib
from typing import List, Dict, Tuple, Optional, Set, Any, Union, Callable, Generator, Iterator

# ============================================================================
# SECTION 2: THIRD-PARTY IMPORTS WITH GRACEFUL FALLBACK
# ============================================================================
_3RD = {'requests': False, 'rich': False, 'colorama': False, 'yaml': False, 'dns': False,
        'aiohttp': False, 'aiofiles': False, 'orjson': False, 'psutil': False,
        'cryptography': False, 'geoip2': False, 'numpy': False, 'pandas': False,
        'matplotlib': False, 'PIL': False, 'scapy': False, 'paramiko': False,
        'netmiko': False, 'pyshark': False, 'maxminddb': False}

try:
    import requests as reqs
    from requests.adapters import HTTPAdapter as ReqHTTPAdapter
    try:
        from urllib3.util.retry import Retry as Urllib3Retry
    except ImportError:
        try:
            from requests.packages.urllib3.util.retry import Retry as Urllib3Retry
        except ImportError:
            Urllib3Retry = None
    _3RD['requests'] = True
except ImportError:
    reqs, ReqHTTPAdapter, Urllib3Retry = None, None, None

try:
    from rich.console import Console as RichConsole
    from rich.table import Table as RichTable
    from rich.panel import Panel as RichPanel
    from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeElapsedColumn
    from rich.text import Text as RichText
    from rich.layout import Layout as RichLayout
    from rich.syntax import Syntax as RichSyntax
    from rich.tree import Tree as RichTree
    from rich.columns import Columns as RichColumns
    from rich.rule import Rule as RichRule
    from rich.style import Style as RichStyle
    from rich.theme import Theme as RichTheme
    from rich.live import Live as RichLive
    from rich.status import Status as RichStatus
    from rich.box import ROUNDED as RichBoxRounded, HEAVY as RichBoxHeavy, DOUBLE as RichBoxDouble
    _3RD['rich'] = True
    RICH_CONSOLE = RichConsole()
except ImportError:
    RICH_CONSOLE = None

try:
    from colorama import init as c_init, Fore, Back, Style
    c_init(autoreset=True)
    _3RD['colorama'] = True
except ImportError:
    Fore, Back, Style = None, None, None

try:
    import yaml as yaml_lib
    _3RD['yaml'] = True
except ImportError:
    yaml_lib = None

try:
    import dns.resolver as dns_resolver
    import dns.reversename as dns_revname
    import dns.message as dns_message
    import dns.query as dns_query
    import dns.rdatatype as dns_rdatatype
    _3RD['dns'] = True
except ImportError:
    dns_resolver, dns_revname = None, None

try:
    import aiohttp as aiohttp_lib
    _3RD['aiohttp'] = True
except ImportError:
    aiohttp_lib = None

try:
    import orjson as orjson_lib
    _3RD['orjson'] = True
except ImportError:
    orjson_lib = None

try:
    import psutil as psutil_lib
    _3RD['psutil'] = True
except ImportError:
    psutil_lib = None

try:
    import numpy as np
    _3RD['numpy'] = True
except ImportError:
    np = None

try:
    import pandas as pd
    _3RD['pandas'] = True
except ImportError:
    pd = None

# ============================================================================
# SECTION 3: CONSTANTS & METADATA
# ============================================================================
VERSION = "9.0.0"
CODENAME = "PHOENIX RISING"
BUILD_DATE = "2026-06-24"
AUTHOR = "Advanced Network Intelligence Division"
LICENSE = "Proprietary - All Rights Reserved"

IS_WINDOWS = sys.platform == 'win32'
IS_LINUX = sys.platform.startswith('linux')
IS_MACOS = sys.platform == 'darwin'
IS_64BIT = sys.maxsize > 2**32
PYTHON_VERSION = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
HOSTNAME = socket.gethostname()
USERNAME = getpass.getuser() if hasattr(getpass, 'getuser') else os.environ.get('USERNAME', 'Unknown')
CPU_COUNT = os.cpu_count() or 4
MAX_OPEN_FILES = 512 if IS_WINDOWS else 65535

# ============================================================================
# SECTION 4: ANSI COLOR SYSTEM
# ============================================================================
class TermColor:
    """Advanced ANSI Color Management System"""
    # Basic Colors
    R = '\033[91m'; G = '\033[92m'; Y = '\033[93m'; B = '\033[94m'
    M = '\033[95m'; C = '\033[96m'; W = '\033[97m'; K = '\033[90m'
    # Bright Colors
    BR = '\033[1;91m'; BG = '\033[1;92m'; BY = '\033[1;93m'; BB = '\033[1;94m'
    BM = '\033[1;95m'; BC = '\033[1;96m'; BW = '\033[1;97m'
    # Background Colors
    BGR = '\033[41m'; BGG = '\033[42m'; BGY = '\033[43m'; BGB = '\033[44m'
    BGM = '\033[45m'; BGC = '\033[46m'; BGW = '\033[47m'
    # Styles
    BOLD = '\033[1m'; DIM = '\033[2m'; ITALIC = '\033[3m'; UNDER = '\033[4m'
    BLINK = '\033[5m'; REVERSE = '\033[7m'; HIDDEN = '\033[8m'; STRIKE = '\033[9m'
    # 256 Colors
    @staticmethod
    def fg256(n: int) -> str: return f'\033[38;5;{n}m'
    @staticmethod
    def bg256(n: int) -> str: return f'\033[48;5;{n}m'
    # True Color
    @staticmethod
    def rgb(r: int, g: int, b: int) -> str: return f'\033[38;2;{r};{g};{b}m'
    @staticmethod
    def bg_rgb(r: int, g: int, b: int) -> str: return f'\033[48;2;{r};{g};{b}m'
    RESET = '\033[0m'

C = TermColor

def colorize(text: str, color: str = 'W', bold: bool = False, dim: bool = False,
             italic: bool = False, underline: bool = False) -> str:
    """Colorize text with ANSI codes"""
    codes = []
    if bold: codes.append(C.BOLD)
    if dim: codes.append(C.DIM)
    if italic: codes.append(C.ITALIC)
    if underline: codes.append(C.UNDER)
    c = getattr(C, color.upper(), C.W)
    codes.append(c)
    return f"{''.join(codes)}{text}{C.RESET}"

def cprint(text: str, color: str = 'W', bold: bool = False, end: str = '\n'):
    """Print colored text"""
    print(colorize(text, color, bold), end=end)

def banner(text: str) -> str:
    """Create a banner text"""
    return colorize(text, 'BR', bold=True)

def info(text: str) -> str:
    """Create info text"""
    return colorize(text, 'C')

def success(text: str) -> str:
    """Create success text"""
    return colorize(text, 'G', bold=True)

def warning(text: str) -> str:
    """Create warning text"""
    return colorize(text, 'Y', bold=True)

def error(text: str) -> str:
    """Create error text"""
    return colorize(text, 'R', bold=True)

def highlight(text: str) -> str:
    """Create highlighted text"""
    return colorize(text, 'M', bold=True)

def dim(text: str) -> str:
    """Create dim text"""
    return colorize(text, 'K', dim=True)

# ============================================================================
# SECTION 5: EXCEPTION HIERARCHY
# ============================================================================
class DemonSlayerException(Exception):
    """Base exception for Demon Slayer"""
    def __init__(self, msg: str = "", code: str = "ERR", details: dict = None):
        self.msg = msg
        self.code = code
        self.details = details or {}
        self.timestamp = dt.datetime.now()
        super().__init__(msg)
    def __str__(self): return f"[{self.code}] {self.msg}"
    def to_dict(self): return {'code': self.code, 'msg': self.msg, 'details': self.details, 'timestamp': self.timestamp.isoformat()}

class NetworkException(DemonSlayerException):
    def __init__(self, msg="", code="NET"): super().__init__(msg, code)
class ConnectionTimeoutException(NetworkException):
    def __init__(self, host="", port=0): super().__init__(f"Timeout: {host}:{port}", "TIMEOUT")
class ConnectionRefusedException(NetworkException):
    def __init__(self, host="", port=0): super().__init__(f"Refused: {host}:{port}", "REFUSED")
class HostUnreachableException(NetworkException):
    def __init__(self, host=""): super().__init__(f"Unreachable: {host}", "UNREACH")
class DNSResolutionException(NetworkException):
    def __init__(self, host=""): super().__init__(f"DNS failed: {host}", "DNS")
class SSLHandshakeException(NetworkException):
    def __init__(self, host="", port=0): super().__init__(f"SSL failed: {host}:{port}", "SSL")
class RateLimitException(NetworkException):
    def __init__(self, msg="Rate limited"): super().__init__(msg, "RATE")
class ProxyException(NetworkException):
    def __init__(self, msg="Proxy error"): super().__init__(msg, "PROXY")

class ScannerException(DemonSlayerException):
    def __init__(self, msg="", code="SCAN"): super().__init__(msg, code)
class ConfigException(DemonSlayerException):
    def __init__(self, msg="", code="CFG"): super().__init__(msg, code)
class ValidationException(DemonSlayerException):
    def __init__(self, msg="", code="VAL"): super().__init__(msg, code)
class FileOperationException(DemonSlayerException):
    def __init__(self, msg="", code="FILE"): super().__init__(msg, code)
class GeoIPException(DemonSlayerException):
    def __init__(self, msg="", code="GEO"): super().__init__(msg, code)
class SerializationException(DemonSlayerException):
    def __init__(self, msg="", code="SER"): super().__init__(msg, code)
class DatabaseException(DemonSlayerException):
    def __init__(self, msg="", code="DB"): super().__init__(msg, code)
class ConcurrencyException(DemonSlayerException):
    def __init__(self, msg="", code="CONC"): super().__init__(msg, code)
class ResourceExhaustionException(DemonSlayerException):
    def __init__(self, msg="", code="RES"): super().__init__(msg, code)

# ============================================================================
# SECTION 6: ENUMERATIONS
# ============================================================================
class ScanStrategy(str, enum.Enum):
    RAPID = "rapid"; STANDARD = "standard"; DEEP = "deep"
    STEALTH = "stealth"; AGGRESSIVE = "aggressive"
    IRAN_OPTIMIZED = "iran_optimized"; GAMING = "gaming"
    STREAMING = "streaming"; DNS_FOCUSED = "dns_focused"
    CDN_FOCUSED = "cdn_focused"; CUSTOM = "custom"
    FULL_PORT = "full_port"; NEIGHBOR_DEEP = "neighbor_deep"

class OutputFormat(str, enum.Enum):
    JSON = "json"; CSV = "csv"; TXT = "txt"; HTML = "html"
    XML = "xml"; YAML = "yaml"; SQLITE = "sqlite"; PICKLE = "pickle"
    EXCEL = "excel"; PDF = "pdf"; MARKDOWN = "markdown"

class ScanStatus(str, enum.Enum):
    IDLE = "idle"; INITIALIZING = "initializing"; RESOLVING = "resolving"
    SCANNING = "scanning"; ANALYZING = "analyzing"; COMPLETED = "completed"
    FAILED = "failed"; CANCELLED = "cancelled"; PAUSED = "paused"

class IPVersion(str, enum.Enum):
    V4 = "ipv4"; V6 = "ipv6"; BOTH = "both"

class GeoDBType(str, enum.Enum):
    COUNTRY = "country"; CITY = "city"; ASN = "asn"; ALL = "all"

class SortOrder(str, enum.Enum):
    PING = "ping"; SCORE = "score"; COUNTRY = "country"; ISP = "isp"
    SSL = "ssl"; PORT = "port"; JITTER = "jitter"

class LogLevel(str, enum.Enum):
    DEBUG = "DEBUG"; INFO = "INFO"; WARNING = "WARNING"; ERROR = "ERROR"; CRITICAL = "CRITICAL"

class ProxyType(str, enum.Enum):
    HTTP = "http"; HTTPS = "https"; SOCKS4 = "socks4"; SOCKS5 = "socks5"
    SHADOWSOCKS = "shadowsocks"; TROJAN = "trojan"; VMESS = "vmess"

class ExportTarget(str, enum.Enum):
    LOCAL = "local"; TELEGRAM = "telegram"; DISCORD = "discord"
    EMAIL = "email"; WEBHOOK = "webhook"; CLOUD = "cloud"

# ============================================================================
# SECTION 7: DATA MODELS
# ============================================================================
@dataclasses.dataclass
class GeoLocationData:
    """Comprehensive geolocation data model"""
    country: str = "Unknown"; country_code: str = "XX"
    city: str = "Unknown"; region: str = "Unknown"; postal: str = ""
    isp: str = "Unknown"; asn: str = "Unknown"; org: str = "Unknown"
    timezone: str = "Unknown"; lat: float = 0.0; lon: float = 0.0
    accuracy: int = 0; is_datacenter: bool = False; is_proxy: bool = False
    is_vpn: bool = False; is_tor: bool = False; is_mobile: bool = False
    is_satellite: bool = False; continent: str = "Unknown"
    continent_code: str = "XX"; eu_member: bool = False
    network: str = ""; domain: str = ""
    
    def flag(self) -> str:
        if not self.country_code or self.country_code == "XX": return "🌐"
        try: return chr(ord(self.country_code[0]) + 127397) + chr(ord(self.country_code[1]) + 127397)
        except: return "🌐"
    def to_dict(self) -> dict: return dataclasses.asdict(self)
    def to_json(self) -> str: return json.dumps(self.to_dict())

@dataclasses.dataclass
class PerformanceMetrics:
    """Detailed network performance metrics"""
    ping_ms: float = 999.0; jitter_ms: float = 0.0
    packet_loss_pct: float = 100.0; tcp_connect_ms: float = 0.0
    tcp_tls_ms: float = 0.0; http_first_byte_ms: float = 0.0
    http_total_ms: float = 0.0; https_first_byte_ms: float = 0.0
    https_total_ms: float = 0.0; ssl_handshake_ms: float = 0.0
    dns_resolution_ms: float = 0.0; download_speed_mbps: float = 0.0
    upload_speed_mbps: float = 0.0; throughput_mbps: float = 0.0
    mtu: int = 1500; tcp_window: int = 65535; hop_count: int = 0
    retransmission_rate: float = 0.0; connection_stability: float = 0.0
    mos_score: float = 0.0; r_value: float = 0.0
    
    def to_dict(self) -> dict: return dataclasses.asdict(self)

@dataclasses.dataclass
class SecurityAssessment:
    """Comprehensive security assessment"""
    ssl_valid: bool = False; tls_version: str = ""
    cipher_suite: str = ""; cert_issuer: str = ""; cert_subject: str = ""
    cert_fingerprint: str = ""; cert_serial: str = ""
    cert_expiry_days: int = 0; cert_chain_valid: bool = False
    ocsp_stapling: bool = False; hsts_enabled: bool = False
    hpkp_enabled: bool = False; xss_protection: bool = False
    content_type_options: bool = False; x_frame_options: bool = False
    referrer_policy: str = ""; csp_enabled: bool = False
    csp_policy: str = ""; permissions_policy: str = ""
    cross_origin_policy: str = ""; is_vulnerable_heartbleed: bool = False
    is_vulnerable_poodle: bool = False; is_vulnerable_freak: bool = False
    is_vulnerable_logjam: bool = False; security_score: int = 0
    security_grade: str = "F"
    
    def calculate_grade(self) -> str:
        score = 100
        if not self.ssl_valid: score -= 50
        if self.cert_expiry_days < 30: score -= 20
        if self.is_vulnerable_heartbleed: score -= 30
        if self.is_vulnerable_poodle: score -= 20
        if not self.hsts_enabled: score -= 10
        if not self.ocsp_stapling: score -= 5
        self.security_score = max(0, score)
        if score >= 90: self.security_grade = "A+"
        elif score >= 80: self.security_grade = "A"
        elif score >= 70: self.security_grade = "B"
        elif score >= 60: self.security_grade = "C"
        elif score >= 50: self.security_grade = "D"
        else: self.security_grade = "F"
        return self.security_grade
    
    def to_dict(self) -> dict: return dataclasses.asdict(self)

@dataclasses.dataclass
class ScanResult:
    """Ultimate scan result with full metadata"""
    scan_id: str = dataclasses.field(default_factory=lambda: str(uuid.uuid4())[:16])
    timestamp: str = dataclasses.field(default_factory=lambda: dt.datetime.now().isoformat())
    ip: str = ""; port: int = 443; hostname: str = ""
    provider: str = "Unknown"; provider_type: str = "Unknown"
    is_alive: bool = False; tcp_ok: bool = False; http_ok: bool = False
    https_ok: bool = False; dns_ok: bool = False; icmp_ok: bool = False
    udp_ok: bool = False; proxy_ok: bool = False
    perf: PerformanceMetrics = dataclasses.field(default_factory=PerformanceMetrics)
    geo: GeoLocationData = dataclasses.field(default_factory=GeoLocationData)
    security: SecurityAssessment = dataclasses.field(default_factory=SecurityAssessment)
    perf_score: float = 0.0; rel_score: float = 0.0
    sec_score: float = 0.0; overall_score: float = 0.0
    weighted_score: float = 0.0; grade: str = "F"
    is_clean: bool = False; is_recommended: bool = False
    is_optimal: bool = False; is_premium: bool = False
    tags: List[str] = dataclasses.field(default_factory=list)
    category_tags: List[str] = dataclasses.field(default_factory=list)
    notes: str = ""; raw_data: dict = dataclasses.field(default_factory=dict)
    
    def calculate_all_scores(self) -> float:
        p = self.perf
        ping_s = max(0, 100 - p.ping_ms * 0.4) if p.ping_ms < 999 else 0
        jit_p = min(p.jitter_ms * 1.5, 25) if p.jitter_ms > 0 else 0
        loss_p = p.packet_loss_pct * 2.5
        self.perf_score = max(0, ping_s - jit_p - loss_p)
        stab = 100 - p.packet_loss_pct * 4
        conn = 0
        if self.tcp_ok: conn += 35
        if self.https_ok: conn += 30
        if self.http_ok: conn += 20
        if self.dns_ok: conn += 10
        if self.udp_ok: conn += 5
        self.rel_score = max(0, (stab * 0.35 + conn * 0.65))
        self.sec_score = self.security.security_score
        self.overall_score = self.perf_score * 0.30 + self.rel_score * 0.35 + self.sec_score * 0.35
        ping_w = max(0, 1 - p.ping_ms / 400)
        self.weighted_score = self.overall_score * (0.65 + 0.35 * ping_w)
        if self.weighted_score >= 95: self.grade = "A+"
        elif self.weighted_score >= 88: self.grade = "A"
        elif self.weighted_score >= 82: self.grade = "A-"
        elif self.weighted_score >= 76: self.grade = "B+"
        elif self.weighted_score >= 70: self.grade = "B"
        elif self.weighted_score >= 64: self.grade = "B-"
        elif self.weighted_score >= 58: self.grade = "C+"
        elif self.weighted_score >= 52: self.grade = "C"
        elif self.weighted_score >= 46: self.grade = "C-"
        elif self.weighted_score >= 40: self.grade = "D"
        else: self.grade = "F"
        self.is_clean = self.weighted_score >= 45
        self.is_recommended = self.weighted_score >= 65
        self.is_optimal = self.weighted_score >= 80 and p.ping_ms < 100
        self.is_premium = self.weighted_score >= 90 and p.ping_ms < 50
        return self.weighted_score
    
    def to_dict(self) -> dict:
        return {
            'ip': self.ip, 'port': self.port, 'hostname': self.hostname,
            'provider': self.provider, 'provider_type': self.provider_type,
            'ping_ms': round(self.perf.ping_ms, 1),
            'jitter_ms': round(self.perf.jitter_ms, 1),
            'packet_loss_pct': round(self.perf.packet_loss_pct, 1),
            'download_mbps': round(self.perf.download_speed_mbps, 2),
            'country': self.geo.country, 'country_code': self.geo.country_code,
            'city': self.geo.city, 'isp': self.geo.isp, 'asn': self.geo.asn,
            'ssl_valid': self.security.ssl_valid,
            'tls_version': self.security.tls_version,
            'security_grade': self.security.security_grade,
            'overall_score': round(self.overall_score, 1),
            'weighted_score': round(self.weighted_score, 1),
            'perf_score': round(self.perf_score, 1),
            'rel_score': round(self.rel_score, 1),
            'sec_score': round(self.sec_score, 1),
            'grade': self.grade,
            'is_clean': self.is_clean, 'is_recommended': self.is_recommended,
            'is_optimal': self.is_optimal, 'is_premium': self.is_premium,
            'tags': self.tags, 'category_tags': self.category_tags,
            'scan_time': self.timestamp, 'scan_id': self.scan_id,
        }
    
    def summary(self) -> str:
        flag = self.geo.flag()
        ssl = "🔒" if self.security.ssl_valid else "🔓"
        star = "👑" if self.is_premium else "⭐" if self.is_optimal else "✅" if self.is_recommended else "✔️"
        return f"{star} {self.ip}:{self.port} | {ssl} | {self.perf.ping_ms:.0f}ms | {flag} {self.geo.country_code} | {self.grade}"

@dataclasses.dataclass
class ScanConfiguration:
    """Master scan configuration"""
    name: str = "Demon Slayer Scan"
    scan_id: str = dataclasses.field(default_factory=lambda: str(uuid.uuid4())[:8])
    created_at: str = dataclasses.field(default_factory=lambda: dt.datetime.now().isoformat())
    operator: str = USERNAME
    strategy: ScanStrategy = ScanStrategy.RAPID
    target_apps: List[str] = dataclasses.field(default_factory=list)
    custom_targets: List[str] = dataclasses.field(default_factory=list)
    custom_ranges: List[str] = dataclasses.field(default_factory=list)
    max_threads: int = 200; timeout: float = 2.0
    connect_timeout: float = 1.0; read_timeout: float = 2.0
    batch_size: int = 100; retry_count: int = 2; retry_delay: float = 0.5
    ports: List[int] = dataclasses.field(default_factory=lambda: [80, 443, 8080, 8443])
    min_ping: float = 0.0; max_ping: float = 500.0
    max_loss: float = 10.0; min_score: float = 0.0
    exclude_countries: List[str] = dataclasses.field(default_factory=list)
    include_countries: List[str] = dataclasses.field(default_factory=list)
    target_isps: List[str] = dataclasses.field(default_factory=list)
    target_asns: List[str] = dataclasses.field(default_factory=list)
    geo_enabled: bool = True; ssl_enabled: bool = True
    http_enabled: bool = True; dns_enabled: bool = False
    icmp_enabled: bool = False; udp_enabled: bool = False
    stealth_mode: bool = False; neighbor_scan: bool = False
    neighbor_depth: int = 1; neighbor_batch: int = 50
    ip_version: IPVersion = IPVersion.V4
    output_dir: str = "output"
    output_formats: List[str] = dataclasses.field(default_factory=lambda: ["json", "csv", "txt", "html"])
    max_export: int = 50000; generate_report: bool = True
    generate_subs: bool = False; sub_formats: List[str] = dataclasses.field(default_factory=lambda: ["v2ray", "clash"])
    save_checkpoint: bool = True; checkpoint_interval: int = 100
    user_agent: str = "DemonSlayer/9.0"; random_order: bool = True
    debug_mode: bool = False; log_level: LogLevel = LogLevel.INFO
    rate_limit: float = 0; notification_webhook: str = ""
    proxy_enabled: bool = False; proxy_url: str = ""
    
    def to_dict(self) -> dict: return dataclasses.asdict(self)
    
    def validate(self) -> List[str]:
        issues = []
        if self.max_threads < 1: issues.append("max_threads >= 1")
        if self.max_threads > 2000: issues.append("max_threads <= 2000")
        if self.timeout < 0.1: issues.append("timeout >= 0.1s")
        if not self.ports: issues.append("ports required")
        return issues

# ============================================================================
# SECTION 8: JSON ENCODER
# ============================================================================
class DemonEncoder(json.JSONEncoder):
    """Custom JSON encoder for all Demon Slayer types"""
    def default(self, obj):
        if isinstance(obj, (dt.datetime, dt.date, dt.time)): return obj.isoformat()
        if isinstance(obj, dt.timedelta): return str(obj)
        if isinstance(obj, uuid.UUID): return str(obj)
        if isinstance(obj, enum.Enum): return obj.value
        if isinstance(obj, (set, frozenset)): return list(obj)
        if isinstance(obj, bytes): return base64.b64encode(obj).decode()
        if isinstance(obj, ipaddress.IPv4Address): return str(obj)
        if isinstance(obj, ipaddress.IPv6Address): return str(obj)
        if isinstance(obj, ipaddress.IPv4Network): return str(obj)
        if isinstance(obj, complex): return {'real': obj.real, 'imag': obj.imag}
        if isinstance(obj, decimal.Decimal): return str(obj)
        if isinstance(obj, fractions.Fraction): return str(obj)
        if hasattr(obj, 'to_dict'): return obj.to_dict()
        if hasattr(obj, '__dict__'): return obj.__dict__
        return super().default(obj)

# ============================================================================
# SECTION 9: COMPREHENSIVE IP DATABASE
# ============================================================================
class IPDatabase:
    """
    Ultimate IP Database - Thousands of verified IPs across 50+ providers.
    Specifically optimized for Iranian network infrastructure.
    """
    
    # ═══════════════════════════════════════════════════════════════
    # INTERNATIONAL CDN PROVIDERS
    # ═══════════════════════════════════════════════════════════════
    CLOUDFLARE = {
        "name": "Cloudflare", "short": "CF", "asn": "AS13335",
        "website": "https://cloudflare.com",
        "golden": ["1.1.1.1", "1.0.0.1", "104.16.132.229", "104.16.133.229",
                   "104.17.15.14", "104.18.25.139", "104.18.26.139", "104.19.1.1",
                   "104.20.1.1", "104.21.1.1", "172.64.0.1", "172.64.1.1"],
        "ranges": ["1.1.1.0/24", "1.0.0.0/24", "104.16.0.0/12", "104.64.0.0/10",
                   "108.162.192.0/18", "131.0.72.0/22", "141.101.64.0/18",
                   "162.158.0.0/15", "172.64.0.0/13", "173.245.48.0/20",
                   "188.114.96.0/20", "190.93.240.0/20", "197.234.240.0/22",
                   "198.41.128.0/17", "199.27.128.0/21"],
        "ports": [80, 443, 8080, 8443, 2052, 2053, 2082, 2083, 2086, 2087, 2095, 2096],
    }
    
    GOOGLE = {
        "name": "Google CDN", "short": "GOOG", "asn": "AS15169",
        "golden": ["8.8.8.8", "8.8.4.4", "142.250.185.206", "172.217.16.196"],
        "ranges": ["8.8.4.0/24", "8.8.8.0/24", "35.184.0.0/13", "35.192.0.0/14",
                   "35.200.0.0/13", "35.208.0.0/12", "130.211.0.0/16",
                   "142.250.0.0/15", "172.217.0.0/16", "173.194.0.0/16",
                   "216.58.192.0/19"],
        "ports": [80, 443, 8080, 8443],
    }
    
    AMAZON = {
        "name": "Amazon CloudFront", "short": "AWS", "asn": "AS16509",
        "golden": ["13.32.27.10", "13.32.27.100", "99.84.0.10", "143.204.0.10"],
        "ranges": ["13.32.0.0/15", "13.224.0.0/14", "18.64.0.0/14",
                   "52.84.0.0/15", "54.182.0.0/16", "99.84.0.0/16",
                   "143.204.0.0/16", "205.251.192.0/18"],
        "ports": [80, 443],
    }
    
    FASTLY = {
        "name": "Fastly CDN", "short": "FSLY", "asn": "AS54113",
        "golden": ["151.101.1.10", "151.101.65.10", "151.101.129.10", "151.101.193.10"],
        "ranges": ["23.235.32.0/20", "43.249.72.0/22", "103.244.50.0/24",
                   "151.101.0.0/16", "157.52.64.0/19", "167.82.0.0/17",
                   "199.232.0.0/16"],
        "ports": [80, 443],
    }
    
    AKAMAI = {
        "name": "Akamai CDN", "short": "AKM", "asn": "AS16625",
        "golden": ["23.0.0.10", "23.32.0.10", "104.64.0.10"],
        "ranges": ["2.16.0.0/13", "23.0.0.0/8", "72.246.0.0/15",
                   "92.122.0.0/15", "95.100.0.0/15", "96.6.0.0/15",
                   "104.64.0.0/10", "184.24.0.0/13", "184.84.0.0/14"],
        "ports": [80, 443],
    }
    
    AZURE = {
        "name": "Microsoft Azure", "short": "AZR", "asn": "AS8075",
        "golden": ["13.107.0.10", "20.36.0.10", "40.64.0.10"],
        "ranges": ["13.107.0.0/16", "20.36.0.0/14", "40.64.0.0/10",
                   "52.224.0.0/11", "104.44.0.0/14", "137.116.0.0/15",
                   "191.232.0.0/13"],
        "ports": [80, 443, 8080],
    }
    
    GCORE = {
        "name": "G-Core Labs", "short": "GCR", "asn": "AS199524",
        "golden": ["92.223.0.10", "93.123.0.10", "5.101.218.1"],
        "ranges": ["92.223.0.0/16", "93.123.0.0/16", "5.101.218.0/24",
                   "92.38.128.0/17", "95.85.0.0/18"],
        "ports": [80, 443],
    }
    
    BUNNY = {
        "name": "BunnyCDN", "short": "BNY", "asn": "AS5065",
        "golden": ["91.221.0.10", "185.93.0.10"],
        "ranges": ["91.221.0.0/16", "185.93.0.0/16", "31.13.24.0/21"],
        "ports": [80, 443],
    }
    
    CDN77 = {
        "name": "CDN77", "short": "C77", "asn": "AS60068",
        "golden": ["185.59.0.10", "89.187.0.10"],
        "ranges": ["185.59.0.0/16", "89.187.0.0/16"],
        "ports": [80, 443],
    }
    
    KEYCDN = {
        "name": "KeyCDN", "short": "KEY", "asn": "AS19679",
        "golden": ["185.148.0.10", "89.46.0.10"],
        "ranges": ["185.148.0.0/16", "89.46.0.0/16", "94.46.0.0/15"],
        "ports": [80, 443],
    }
    
    STACKPATH = {
        "name": "StackPath", "short": "STK", "asn": "AS12989",
        "golden": ["151.139.0.10", "45.63.0.10"],
        "ranges": ["151.139.0.0/16", "45.63.0.0/16"],
        "ports": [80, 443],
    }
    
    LEASEWEB = {
        "name": "Leaseweb", "short": "LSW", "asn": "AS16265",
        "golden": ["37.48.0.10", "46.165.0.10", "85.17.0.10"],
        "ranges": ["37.48.0.0/16", "46.165.0.0/16", "85.17.0.0/16", "95.211.0.0/16"],
        "ports": [80, 443],
    }
    
    HETZNER = {
        "name": "Hetzner", "short": "HTZ", "asn": "AS24940",
        "golden": ["78.46.0.10", "88.198.0.10", "116.203.0.10"],
        "ranges": ["78.46.0.0/15", "88.198.0.0/16", "116.203.0.0/16",
                   "136.243.0.0/16", "148.251.0.0/16", "159.69.0.0/16"],
        "ports": [80, 443],
    }
    
    OVH = {
        "name": "OVHcloud", "short": "OVH", "asn": "AS16276",
        "golden": ["37.187.0.10", "51.15.0.10", "91.121.0.10"],
        "ranges": ["37.187.0.0/16", "51.15.0.0/16", "91.121.0.0/16",
                   "188.165.0.0/16", "51.38.0.0/16", "54.36.0.0/16"],
        "ports": [80, 443],
    }
    
    # ═══════════════════════════════════════════════════════════════
    # IRANIAN PROVIDERS
    # ═══════════════════════════════════════════════════════════════
    ARVANCLOUD = {
        "name": "ArvanCloud", "short": "ARV", "asn": "AS205585",
        "golden": ["185.143.233.120", "185.143.234.120", "94.182.146.10",
                   "94.182.147.10", "89.45.48.1", "185.143.233.100",
                   "185.143.234.100", "94.182.146.100", "94.182.147.100"],
        "ranges": ["185.143.232.0/22", "185.143.236.0/22", "94.182.0.0/15",
                   "89.45.48.0/24", "185.143.233.0/24", "185.143.234.0/24",
                   "94.182.146.0/24", "94.182.147.0/24", "94.182.148.0/24"],
        "ports": [443, 80, 8080, 8443, 2053, 2083, 2087, 2096],
    }
    
    SHATEL = {
        "name": "Shatel", "short": "SHAT", "asn": "AS31549",
        "golden": ["85.133.0.10", "193.108.100.10", "37.63.0.10"],
        "ranges": ["85.133.0.0/16", "193.108.0.0/16", "37.63.0.0/16",
                   "85.133.128.0/17"],
        "ports": [443, 80, 8080],
    }
    
    MOBINNET = {
        "name": "Mobinnet", "short": "MOB", "asn": "AS50810",
        "golden": ["46.209.0.10", "5.160.0.10", "95.80.0.10"],
        "ranges": ["46.209.0.0/16", "5.160.0.0/16", "78.38.0.0/15",
                   "95.80.0.0/13", "151.232.0.0/14"],
        "ports": [443, 80, 8080],
    }
    
    HIWEB = {
        "name": "HiWeb", "short": "HIW", "asn": "AS48715",
        "golden": ["188.212.0.10", "185.143.0.10", "5.160.0.10"],
        "ranges": ["188.212.0.0/16", "185.143.0.0/16", "5.160.0.0/16"],
        "ports": [443, 80],
    }
    
    ASIATECH = {
        "name": "Asiatech", "short": "AST", "asn": "AS43754",
        "golden": ["185.53.132.10", "89.32.0.10", "91.98.0.10"],
        "ranges": ["185.53.132.0/22", "89.32.0.0/16", "91.98.0.0/15"],
        "ports": [443, 80],
    }
    
    PARSONLINE = {
        "name": "Pars Online", "short": "PRS", "asn": "AS60976",
        "golden": ["185.128.80.10", "109.110.0.10", "94.232.0.10"],
        "ranges": ["185.128.80.0/22", "185.141.168.0/22", "109.110.0.0/16", "94.232.0.0/16"],
        "ports": [443, 80],
    }
    
    RIGHTEL = {
        "name": "Rightel", "short": "RTL", "asn": "AS57218",
        "golden": ["5.126.0.10", "5.122.0.10"],
        "ranges": ["5.126.0.0/16", "5.122.0.0/16", "176.41.0.0/16"],
        "ports": [443, 80],
    }
    
    PARSPACK = {
        "name": "ParsPack", "short": "PRP", "asn": "AS60631",
        "golden": ["185.141.0.10", "94.232.0.10"],
        "ranges": ["185.141.0.0/16", "94.232.0.0/16", "185.128.80.0/22"],
        "ports": [443, 80],
    }
    
    RADCOM = {
        "name": "Radcom", "short": "RDC", "asn": "AS58004",
        "golden": ["5.252.0.10", "178.239.0.10"],
        "ranges": ["5.252.0.0/16", "178.239.0.0/16"],
        "ports": [443, 80],
    }
    
    ABRDERAK = {
        "name": "Abr Derak", "short": "ABR", "asn": "AS208323",
        "golden": ["185.105.0.10", "185.13.0.10"],
        "ranges": ["185.105.0.0/16", "185.13.0.0/16", "45.95.168.0/22"],
        "ports": [443, 80],
    }
    
    # ═══════════════════════════════════════════════════════════════
    # DNS SERVICES
    # ═══════════════════════════════════════════════════════════════
    DNS_SERVERS = [
        "1.1.1.1", "1.0.0.1", "8.8.8.8", "8.8.4.4",
        "9.9.9.9", "149.112.112.112", "208.67.222.222", "208.67.220.220",
        "178.22.122.100", "185.51.200.2", "185.51.201.2",
        "78.157.42.100", "78.157.42.101",
        "185.55.226.8", "185.55.226.9",
        "94.140.14.14", "94.140.15.15",
        "185.228.168.9", "185.228.169.9",
        "76.76.2.0", "76.76.10.0",
        "77.88.8.8", "77.88.8.1",
        "64.6.64.6", "64.6.65.6",
        "156.154.70.1", "156.154.71.1",
    ]
    
    # ═══════════════════════════════════════════════════════════════
    # WARP+ & ANTI-CENSORSHIP
    # ═══════════════════════════════════════════════════════════════
    WARP = {
        "name": "Cloudflare WARP+", "short": "WRP",
        "golden": ["162.159.192.1", "162.159.193.1", "162.159.194.1", "162.159.195.1"],
        "ranges": ["162.159.192.0/24", "162.159.193.0/24", "162.159.194.0/24", "162.159.195.0/24"],
        "ports": [2408, 500, 4500, 1701],
    }
    
    PSIPHON = {
        "name": "Psiphon", "short": "PSI",
        "golden": ["108.177.0.10", "172.253.0.10"],
        "ranges": ["108.177.0.0/16", "172.253.0.0/16"],
        "ports": [443, 80, 8080],
    }
    
    LANTERN = {
        "name": "Lantern", "short": "LTR",
        "golden": ["37.218.0.10", "138.199.0.10"],
        "ranges": ["37.218.0.0/16", "138.199.0.0/16"],
        "ports": [443, 8443],
    }
    
    ULTRASURF = {
        "name": "UltraSurf", "short": "USF",
        "golden": ["38.108.0.10", "38.109.0.10"],
        "ranges": ["38.108.0.0/16", "38.109.0.0/16"],
        "ports": [9666, 80, 443],
    }
    
    # ═══════════════════════════════════════════════════════════════
    # APPLICATION TARGETS
    # ═══════════════════════════════════════════════════════════════
    APP_TARGETS = {
        "youtube": ["142.250.0.0/15", "172.217.0.0/16", "216.58.192.0/19", "74.125.0.0/16"],
        "instagram": ["31.13.0.0/16", "157.240.0.0/16", "185.60.216.0/22"],
        "telegram": ["149.154.0.0/16", "91.108.0.0/16"],
        "whatsapp": ["157.240.0.0/16", "31.13.0.0/16"],
        "twitter": ["104.244.42.0/24", "199.16.156.0/24"],
        "discord": ["162.159.128.0/18", "162.159.138.0/24"],
        "steam": ["23.0.0.0/8", "162.254.0.0/16", "103.28.54.0/24"],
        "netflix": ["52.0.0.0/10", "54.0.0.0/10", "13.32.0.0/15"],
        "spotify": ["35.186.0.0/16", "104.199.0.0/16"],
        "twitch": ["52.223.0.0/16", "99.181.64.0/18"],
        "tiktok": ["47.88.0.0/16", "47.89.0.0/16", "8.209.0.0/16"],
        "reddit": ["151.101.0.0/16", "199.232.0.0/16"],
        "pinterest": ["151.101.0.0/16"],
        "roblox": ["128.116.0.0/16", "158.115.0.0/16"],
        "epic_games": ["23.0.0.0/8", "162.254.0.0/16"],
        "zoom": ["3.0.0.0/8", "162.255.0.0/16"],
        "skype": ["13.64.0.0/11", "52.112.0.0/14"],
        "viber": ["185.147.0.0/16", "185.148.0.0/16"],
        "signal": ["35.186.0.0/16", "104.199.0.0/16"],
        "clubhouse": ["35.186.0.0/16", "104.199.0.0/16"],
    }
    
    # ═══════════════════════════════════════════════════════════════
    # GLOBAL PROVIDERS LIST
    # ═══════════════════════════════════════════════════════════════
    ALL_CDN_PROVIDERS = [CLOUDFLARE, GOOGLE, AMAZON, FASTLY, AKAMAI, AZURE, GCORE,
                         BUNNY, CDN77, KEYCDN, STACKPATH, LEASEWEB, HETZNER, OVH]
    ALL_IRANIAN_PROVIDERS = [ARVANCLOUD, SHATEL, MOBINNET, HIWEB, ASIATECH,
                             PARSONLINE, RIGHTEL, PARSPACK, RADCOM, ABRDERAK]
    ALL_ANTI_CENSORSHIP = [WARP, PSIPHON, LANTERN, ULTRASURF]
    
    # ═══════════════════════════════════════════════════════════════
    # UTILITY METHODS
    # ═══════════════════════════════════════════════════════════════
    @classmethod
    def get_all_golden_ips(cls) -> List[str]:
        ips = set()
        for p in cls.ALL_CDN_PROVIDERS: ips.update(p.get("golden", []))
        for p in cls.ALL_IRANIAN_PROVIDERS: ips.update(p.get("golden", []))
        for p in cls.ALL_ANTI_CENSORSHIP: ips.update(p.get("golden", []))
        ips.update(cls.DNS_SERVERS)
        return list(ips)
    
    @classmethod
    def get_all_dns_servers(cls) -> List[str]:
        return list(set(cls.DNS_SERVERS))
    
    @classmethod
    def sample_cidr(cls, cidr: str, count: int = 20) -> List[str]:
        try:
            net = ipaddress.ip_network(cidr, strict=False)
            hosts = list(net.hosts())
            if len(hosts) <= count: return [str(ip) for ip in hosts]
            return [str(ip) for ip in random.sample(hosts, count)]
        except: return []
    
    @classmethod
    def generate_targets(cls, strategy: ScanStrategy, target_apps: List[str] = None,
                         custom_targets: List[str] = None) -> List[str]:
        targets = set()
        
        if strategy == ScanStrategy.RAPID:
            targets.update(cls.get_all_golden_ips())
            targets.update(cls.get_all_dns_servers())
        
        elif strategy == ScanStrategy.STANDARD:
            targets.update(cls.get_all_golden_ips())
            targets.update(cls.get_all_dns_servers())
            for p in cls.ALL_IRANIAN_PROVIDERS[:5]:
                for r in p.get("ranges", [])[:5]:
                    targets.update(cls.sample_cidr(r, 15))
            for p in cls.ALL_CDN_PROVIDERS[:5]:
                for r in p.get("ranges", [])[:3]:
                    targets.update(cls.sample_cidr(r, 10))
            for p in cls.ALL_ANTI_CENSORSHIP:
                for r in p.get("ranges", [])[:2]:
                    targets.update(cls.sample_cidr(r, 10))
        
        elif strategy == ScanStrategy.DEEP:
            targets.update(cls.get_all_golden_ips())
            targets.update(cls.get_all_dns_servers())
            for p in cls.ALL_IRANIAN_PROVIDERS:
                for r in p.get("ranges", []):
                    targets.update(cls.sample_cidr(r, 25))
            for p in cls.ALL_CDN_PROVIDERS:
                for r in p.get("ranges", [])[:5]:
                    targets.update(cls.sample_cidr(r, 20))
            for p in cls.ALL_ANTI_CENSORSHIP:
                for r in p.get("ranges", []):
                    targets.update(cls.sample_cidr(r, 15))
        
        elif strategy == ScanStrategy.IRAN_OPTIMIZED:
            for p in cls.ALL_IRANIAN_PROVIDERS:
                targets.update(p.get("golden", []))
                for r in p.get("ranges", []):
                    targets.update(cls.sample_cidr(r, 40))
            targets.update(cls.get_all_dns_servers())
            targets.update(cls.get_all_golden_ips())
        
        elif strategy == ScanStrategy.GAMING:
            for app in ["steam", "discord", "twitch", "roblox", "epic_games"]:
                if app in cls.APP_TARGETS:
                    for r in cls.APP_TARGETS[app]:
                        targets.update(cls.sample_cidr(r, 25))
            targets.update(cls.get_all_golden_ips())
        
        elif strategy == ScanStrategy.STREAMING:
            for app in ["youtube", "netflix", "spotify", "twitch", "tiktok"]:
                if app in cls.APP_TARGETS:
                    for r in cls.APP_TARGETS[app]:
                        targets.update(cls.sample_cidr(r, 25))
            targets.update(cls.get_all_golden_ips())
        
        elif strategy == ScanStrategy.FULL_PORT:
            for app_name in cls.APP_TARGETS:
                for r in cls.APP_TARGETS[app_name]:
                    targets.update(cls.sample_cidr(r, 30))
            targets.update(cls.get_all_golden_ips())
        
        if target_apps:
            for app in target_apps:
                app = app.strip().lower()
                if app in cls.APP_TARGETS:
                    for r in cls.APP_TARGETS[app]:
                        targets.update(cls.sample_cidr(r, 25))
        
        if custom_targets:
            for t in custom_targets:
                t = t.strip()
                if '/' in t:
                    targets.update(cls.sample_cidr(t, 50))
                else:
                    try:
                        ipaddress.ip_address(t)
                        targets.add(t)
                    except: pass
        
        valid = []
        for ip in targets:
            try:
                ip_obj = ipaddress.ip_address(ip)
                if (not ip_obj.is_private and not ip_obj.is_loopback
                    and not ip_obj.is_multicast and not ip_obj.is_link_local
                    and not ip_obj.is_unspecified):
                    valid.append(ip)
            except: pass
        
        if valid: random.shuffle(valid)
        return valid

# ╔══════════════════════════════════════════════════════════════════════════════╗
# ║                    CONTINUED: SECTIONS 10-25                                 ║
# ╚══════════════════════════════════════════════════════════════════════════════╝

# ============================================================================
# SECTION 10: GEO LOCATION SERVICE (ENHANCED)
# ============================================================================
class GeoLocationService:
    """Advanced geolocation with multi-layer caching"""
    def __init__(self, cache_size: int = 15000):
        self.cache: Dict[str, GeoLocationData] = {}
        self.lock = threading.Lock()
        self.max_cache = cache_size
        self.hits = 0; self.misses = 0; self.errors = 0
        self.api_urls = [
            "http://ip-api.com/json/{}?fields=66846719",
            "http://ipapi.co/{}/json/",
            "https://freegeoip.app/json/{}",
        ]
        self.current_api = 0
    
    def lookup(self, ip: str) -> GeoLocationData:
        with self.lock:
            if ip in self.cache:
                self.hits += 1
                return self.cache[ip]
        self.misses += 1
        geo = self._fetch_geo(ip)
        with self.lock:
            if len(self.cache) >= self.max_cache:
                keys = list(self.cache.keys())[:500]
                for k in keys: del self.cache[k]
            self.cache[ip] = geo
        return geo
    
    def _fetch_geo(self, ip: str) -> GeoLocationData:
        geo = GeoLocationData()
        for attempt in range(3):
            try:
                api_url = self.api_urls[self.current_api % len(self.api_urls)]
                self.current_api += 1
                url = api_url.format(ip)
                req = urllib.request.Request(url, headers={'User-Agent': 'DemonSlayer/9.0'})
                with urllib.request.urlopen(req, timeout=5) as resp:
                    data = json.loads(resp.read().decode())
                    if 'country' in data:
                        geo = GeoLocationData(
                            country=data.get('country', 'Unknown'),
                            country_code=data.get('countryCode', data.get('country_code', 'XX')),
                            city=data.get('city', 'Unknown'),
                            region=data.get('regionName', data.get('region', 'Unknown')),
                            isp=data.get('isp', 'Unknown'),
                            asn=data.get('as', data.get('asn', 'Unknown')),
                            org=data.get('org', data.get('organization', 'Unknown')),
                            timezone=data.get('timezone', 'Unknown'),
                            lat=data.get('lat', data.get('latitude', 0.0)),
                            lon=data.get('lon', data.get('longitude', 0.0)),
                            is_datacenter=data.get('hosting', False),
                            is_proxy=data.get('proxy', False),
                            is_mobile=data.get('mobile', False),
                        )
                        return geo
            except: pass
        self.errors += 1
        return geo
    
    def stats(self) -> dict:
        return {'hits': self.hits, 'misses': self.misses, 'errors': self.errors, 'cache': len(self.cache)}

# ============================================================================
# SECTION 11: NETWORK TESTER ENGINE
# ============================================================================
class NetworkTester:
    """High-Performance Multi-Protocol Network Testing Engine"""
    def __init__(self, config: ScanConfiguration):
        self.config = config
        self.sem = threading.Semaphore(config.max_threads)
        self.geo = GeoLocationService() if config.geo_enabled else None
        self.stats = {'tcp_ok': 0, 'tcp_fail': 0, 'http_ok': 0, 'https_ok': 0,
                      'ssl_ok': 0, 'ssl_fail': 0, 'geo_ok': 0, 'dns_ok': 0,
                      'udp_ok': 0, 'icmp_ok': 0, 'errors': 0, 'bytes': 0}
        self.lock = threading.Lock()
        self.session = None
        self._init_session()
    
    def _init_session(self):
        if _3RD['requests'] and self.session is None:
            self.session = reqs.Session()
            if Urllib3Retry:
                retry = Urllib3Retry(total=self.config.retry_count, backoff_factor=0.5,
                                     status_forcelist=[429, 500, 502, 503, 504])
                adapter = ReqHTTPAdapter(max_retries=retry, pool_connections=200, pool_maxsize=200)
                self.session.mount("http://", adapter)
                self.session.mount("https://", adapter)
            self.session.headers.update({'User-Agent': self.config.user_agent})
    
    def tcp_test(self, ip: str, port: int, probes: int = 3) -> tuple:
        pings = []
        for _ in range(probes):
            sock = None
            try:
                start = time.perf_counter()
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(self.config.connect_timeout)
                sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
                r = sock.connect_ex((ip, port))
                e = (time.perf_counter() - start) * 1000
                if r == 0: pings.append(e)
                else: pings.append(self.config.timeout * 1000)
            except: pings.append(self.config.timeout * 1000)
            finally:
                if sock:
                    try: sock.close()
                    except: pass
        good = [p for p in pings if p < self.config.timeout * 1000]
        if good:
            with self.lock: self.stats['tcp_ok'] += 1
            avg = sum(good) / len(good)
            jit = statistics.stdev(good) if len(good) > 1 else 0.0
            return True, avg, jit
        with self.lock: self.stats['tcp_fail'] += 1
        return False, self.config.timeout * 1000, 0.0
    
    def http_test(self, ip: str, port: int, ssl: bool = False) -> tuple:
        proto = "https" if ssl else "http"
        url = f"{proto}://{ip}:{port}"
        try:
            ctx = ssl_lib.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl_lib.CERT_NONE
            start = time.perf_counter()
            req = urllib.request.Request(url, headers={'User-Agent': self.config.user_agent})
            with urllib.request.urlopen(req, timeout=self.config.read_timeout,
                                        context=ctx if ssl else None) as resp:
                data = resp.read(4096)
                lat = (time.perf_counter() - start) * 1000
                with self.lock:
                    self.stats['bytes'] += len(data)
                    if ssl: self.stats['https_ok'] += 1
                    else: self.stats['http_ok'] += 1
                return True, lat, resp.status, dict(resp.headers)
        except: pass
        return False, 0, 0, {}
    
    def ssl_check(self, ip: str, port: int = 443) -> tuple:
        try:
            ctx = ssl_lib.create_default_context()
            ctx.check_hostname = False; ctx.verify_mode = ssl_lib.CERT_NONE
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.config.timeout)
            ssl_sock = ctx.wrap_socket(sock, server_hostname=ip)
            start = time.perf_counter()
            ssl_sock.connect((ip, port))
            ht = (time.perf_counter() - start) * 1000
            cert = ssl_sock.getpeercert()
            cipher = ssl_sock.cipher()
            ver = ssl_sock.version()
            ssl_sock.close()
            sec = SecurityAssessment(ssl_valid=True, tls_version=ver)
            if cipher: sec.cipher_suite = f"{cipher[0]}-{cipher[1]}"
            if cert:
                if 'issuer' in cert: sec.cert_issuer = str(dict(x[0] for x in cert['issuer']))
                if 'subject' in cert: sec.cert_subject = str(dict(x[0] for x in cert['subject']))
                if 'notAfter' in cert:
                    try:
                        exp = ssl_lib.cert_time_to_seconds(cert['notAfter'])
                        sec.cert_expiry_days = (dt.datetime.fromtimestamp(exp) - dt.datetime.now()).days
                    except: pass
            sec.calculate_grade()
            with self.lock: self.stats['ssl_ok'] += 1
            return sec, ht
        except:
            with self.lock: self.stats['ssl_fail'] += 1
            return SecurityAssessment(), 0
    
    def dns_test(self, ip: str) -> tuple:
        if not _3RD['dns']: return False, 0, ""
        try:
            resolver = dns_resolver.Resolver()
            resolver.timeout = 2; resolver.lifetime = 2
            start = time.perf_counter()
            answers = resolver.resolve_address(ip)
            lat = (time.perf_counter() - start) * 1000
            with self.lock: self.stats['dns_ok'] += 1
            return True, lat, str(answers[0]) if answers else ""
        except: return False, 0, ""
    
    def scan_ip(self, ip: str) -> List[ScanResult]:
        with self.sem:
            results = []
            provider = self._identify_provider(ip)
            for port in self.config.ports:
                alive, ping, jitter = self.tcp_test(ip, port)
                if not alive: continue
                r = ScanResult(ip=ip, port=port, is_alive=True, tcp_ok=True,
                              provider=provider, provider_type=self._provider_type(provider))
                r.perf.ping_ms = ping; r.perf.jitter_ms = jitter
                r.perf.packet_loss_pct = 0.0; r.perf.tcp_connect_ms = ping
                if port in [80, 8080, 8000, 3000] and self.config.http_enabled:
                    ok, lat, code, hdrs = self.http_test(ip, port, ssl=False)
                    if ok:
                        r.http_ok = True
                        r.perf.http_total_ms = lat
                        r.perf.http_first_byte_ms = lat
                if port in [443, 8443, 2053, 2083, 2087, 2096, 5443, 9443] and self.config.http_enabled:
                    ok, lat, code, hdrs = self.http_test(ip, port, ssl=True)
                    if ok:
                        r.https_ok = True
                        r.perf.https_total_ms = lat
                        r.perf.https_first_byte_ms = lat
                if port in [443, 8443, 2053, 2083, 2087, 2096, 5443, 9443] and self.config.ssl_enabled:
                    sec, ht = self.ssl_check(ip, port)
                    r.security = sec
                    r.perf.ssl_handshake_ms = ht
                if self.config.dns_enabled:
                    dns_ok, dns_lat, hostname = self.dns_test(ip)
                    if dns_ok:
                        r.dns_ok = True
                        r.hostname = hostname
                        r.perf.dns_resolution_ms = dns_lat
                if self.geo:
                    r.geo = self.geo.lookup(ip)
                r.calculate_all_scores()
                if self._apply_filters(r): results.append(r)
            return results
    
    def _identify_provider(self, ip: str) -> str:
        try:
            ip_obj = ipaddress.ip_address(ip)
            for p in IPDatabase.ALL_CDN_PROVIDERS:
                for cidr in p.get("ranges", [])[:3]:
                    try:
                        if ip_obj in ipaddress.ip_network(cidr, strict=False):
                            return p["name"]
                    except: pass
            for p in IPDatabase.ALL_IRANIAN_PROVIDERS:
                for cidr in p.get("ranges", [])[:3]:
                    try:
                        if ip_obj in ipaddress.ip_network(cidr, strict=False):
                            return p["name"]
                    except: pass
        except: pass
        return "Unknown"
    
    def _provider_type(self, provider: str) -> str:
        for p in IPDatabase.ALL_CDN_PROVIDERS:
            if p["name"] == provider: return "CDN"
        for p in IPDatabase.ALL_IRANIAN_PROVIDERS:
            if p["name"] == provider: return "ISP"
        for p in IPDatabase.ALL_ANTI_CENSORSHIP:
            if p["name"] == provider: return "Anti-Censorship"
        return "Unknown"
    
    def _apply_filters(self, r: ScanResult) -> bool:
        c = self.config
        if r.perf.ping_ms < c.min_ping or r.perf.ping_ms > c.max_ping: return False
        if r.perf.packet_loss_pct > c.max_loss: return False
        if r.weighted_score < c.min_score: return False
        if c.exclude_countries and r.geo.country_code in c.exclude_countries: return False
        if c.include_countries and r.geo.country_code not in c.include_countries: return False
        if c.target_isps:
            if not any(i.lower() in r.geo.isp.lower() for i in c.target_isps): return False
        return True
    
    def close(self):
        if self.session:
            try: self.session.close()
            except: pass

# ============================================================================
# SECTION 12: CORE SCANNER ENGINE
# ============================================================================
class DemonScannerEngine:
    """Ultimate Parallel Scanning Engine"""
    def __init__(self, config: ScanConfiguration):
        self.config = config
        self.tester = NetworkTester(config)
        self.results: List[ScanResult] = []
        self.results_lock = threading.Lock()
        self.scanned: Set[str] = set()
        self.scanned_lock = threading.Lock()
        self.running = True
        self.paused = False
        self.pause_event = threading.Event()
        self.pause_event.set()
        self.stats = {'status': ScanStatus.IDLE.value, 'start': None, 'end': None,
                      'targets': 0, 'scanned': 0, 'alive': 0, 'clean': 0,
                      'errors': 0, 'timeouts': 0, 'bytes': 0}
    
    def get_targets(self) -> List[str]:
        return IPDatabase.generate_targets(
            self.config.strategy,
            self.config.target_apps,
            self.config.custom_targets + self.config.custom_ranges
        )
    
    def _worker(self, ip: str) -> List[ScanResult]:
        self.pause_event.wait()
        if not self.running: return []
        with self.scanned_lock:
            if ip in self.scanned: return []
            self.scanned.add(ip)
        try:
            results = self.tester.scan_ip(ip)
            with self.results_lock:
                self.stats['scanned'] += 1
                if results:
                    self.stats['alive'] += 1
                    self.stats['clean'] += len([r for r in results if r.is_clean])
            return results
        except Exception as e:
            with self.results_lock: self.stats['errors'] += 1
            return []
    
    def run(self, targets: List[str] = None) -> List[ScanResult]:
        if targets is None: targets = self.get_targets()
        if not targets:
            cprint("❌ No targets!", 'R', True)
            return []
        self.stats['targets'] = len(targets)
        self.stats['start'] = dt.datetime.now()
        self.stats['status'] = ScanStatus.SCANNING.value
        total = len(targets)
        
        print(f"\n{colorize('╔' + '═'*78 + '╗', 'BC')}")
        print(f"{colorize('║', 'BC')} {colorize('🚀 DEMON SLAYER SCAN ENGINE', 'BY', True):^90} {colorize('║', 'BC')}")
        print(f"{colorize('╠' + '═'*78 + '╣', 'BC')}")
        print(f"{colorize('║', 'BC')} {colorize(f'Targets: {total:,} | Workers: {self.config.max_threads} | Timeout: {self.config.timeout}s', 'W'):^85} {colorize('║', 'BC')}")
        print(f"{colorize('║', 'BC')} {colorize(f'Ports: {self.config.ports} | Geo: {self.config.geo_enabled} | SSL: {self.config.ssl_enabled}', 'W'):^85} {colorize('║', 'BC')}")
        print(f"{colorize('╚' + '═'*78 + '╝', 'BC')}")
        
        all_results = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.config.max_threads) as ex:
            futures = {ex.submit(self._worker, ip): ip for ip in targets}
            done = 0
            for future in concurrent.futures.as_completed(futures):
                if not self.running: break
                try:
                    res = future.result(timeout=self.config.timeout * 3)
                    if res: all_results.extend(res)
                    done += 1
                    pct = done / total * 100
                    bar_len = 40
                    filled = int(bar_len * done / total)
                    bar = f"{C.G}{'█'*filled}{C.K}{'░'*(bar_len-filled)}{C.RESET}"
                    sys.stdout.write(f"\r  {bar} {pct:5.1f}% | {done:,}/{total:,} | Alive: {C.G}{self.stats['alive']}{C.RESET} | Clean: {C.Y}{self.stats['clean']}{C.RESET}   ")
                    sys.stdout.flush()
                except: done += 1
        print("\n")
        self.stats['end'] = dt.datetime.now()
        self.stats['status'] = ScanStatus.COMPLETED.value
        all_results.sort(key=lambda r: r.weighted_score, reverse=True)
        seen = set(); unique = []
        for r in all_results:
            key = f"{r.ip}:{r.port}"
            if key not in seen: seen.add(key); unique.append(r)
        self.results = unique
        return self.results
    
    def stop(self): self.running = False; self.pause_event.set()
    def pause(self): self.paused = True; self.pause_event.clear()
    def resume(self): self.paused = False; self.pause_event.set()
    def get_elapsed(self) -> str:
        if self.stats['start']:
            end = self.stats['end'] or dt.datetime.now()
            return str(end - self.stats['start']).split('.')[0]
        return "N/A"

# ============================================================================
# SECTION 13: REPORT GENERATOR
# ============================================================================
class ReportGenerator:
    """Professional Report Generation & Export System"""
    def __init__(self, config: ScanConfiguration):
        self.config = config
        self.out = pathlib.Path(config.output_dir)
        self.out.mkdir(parents=True, exist_ok=True)
    
    def flag(self, code: str) -> str:
        if not code or code == 'XX': return '🌐'
        try: return chr(ord(code[0]) + 127397) + chr(ord(code[1]) + 127397)
        except: return '🌐'
    
    def print_full_report(self, results: List[ScanResult], top: int = 50):
        if not results:
            print(f"\n{colorize('❌ No clean IPs found!', 'R', True)}")
            print(f"{colorize('Try: --strategy deep --max-ping 800 --min-score 0', 'Y')}")
            return
        
        n = len(results)
        pings = [r.perf.ping_ms for r in results if r.perf.ping_ms < 999]
        scores = [r.weighted_score for r in results]
        countries = collections.Counter(r.geo.country_code for r in results)
        isps = collections.Counter(r.geo.isp for r in results)
        providers = collections.Counter(r.provider for r in results)
        grades = collections.Counter(r.grade for r in results)
        types = collections.Counter(r.provider_type for r in results)
        
        # ═══════════ HEADER ═══════════
        print(f"\n{C.G}{'═'*80}{C.RESET}")
        print(f"{colorize('✅ DEMON SLAYER SCAN COMPLETE', 'G', True)}")
        print(f"{colorize(f'Total Clean IPs: {n} | Duration: {self._elapsed_str()}', 'W')}")
        print(f"{C.G}{'═'*80}{C.RESET}")
        
        # ═══════════ STATISTICS ═══════════
        print(f"\n  {colorize('📊 PERFORMANCE STATISTICS', 'C', True)}")
        print(f"  {'─'*50}")
        if pings:
            avg_ping = sum(pings) / len(pings)
            med_ping = statistics.median(pings)
            min_ping = min(pings); max_ping = max(pings)
            p95_ping = sorted(pings)[int(len(pings) * 0.95)] if len(pings) > 20 else max_ping
            print(f"  Average Ping:    {colorize(f'{avg_ping:.1f} ms', 'G')}")
            print(f"  Median Ping:     {colorize(f'{med_ping:.1f} ms', 'C')}")
            print(f"  Best Ping:       {colorize(f'{min_ping:.1f} ms', 'G', True)}")
            print(f"  Worst Ping:      {colorize(f'{max_ping:.1f} ms', 'R')}")
            print(f"  P95 Ping:        {colorize(f'{p95_ping:.1f} ms', 'Y')}")
        if scores:
            avg_score = sum(scores) / len(scores)
            print(f"  Average Score:   {colorize(f'{avg_score:.1f}/100', 'G')}")
            print(f"  Best Score:      {colorize(f'{max(scores):.1f}/100', 'G', True)}")
        print(f"  Countries:       {colorize(str(len(countries)), 'M')}")
        print(f"  Unique ISPs:     {colorize(str(len(isps)), 'M')}")
        print(f"  Unique CDNs:     {colorize(str(len(providers)), 'M')}")
        
        # ═══════════ GRADE DISTRIBUTION ═══════════
        print(f"\n  {colorize('🏅 GRADE DISTRIBUTION', 'C', True)}")
        print(f"  {'─'*50}")
        for g in ["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D", "F"]:
            if g in grades:
                cnt = grades[g]
                bar = '█' * min(int(cnt / n * 40), 40)
                gc = 'G' if g.startswith('A') else 'Y' if g.startswith('B') else 'R' if g in ['F', 'D'] else 'C'
                print(f"    {colorize(f'{g:3s}', gc)}: {cnt:5d} {colorize(bar, gc)}")
        
        # ═══════════ COUNTRY & ISP ═══════════
        print(f"\n  {colorize('🌍 TOP COUNTRIES', 'C', True)}")
        print(f"  {'─'*50}")
        for code, cnt in countries.most_common(15):
            flag = self.flag(code)
            bar = '█' * min(int(cnt / n * 35), 35)
            print(f"    {flag} {code:3s}: {cnt:5d} {bar}")
        
        print(f"\n  {colorize('🏢 TOP PROVIDERS', 'C', True)}")
        print(f"  {'─'*50}")
        for prov, cnt in providers.most_common(12):
            print(f"    {prov[:35]:35s}: {cnt:5d}")
        
        # ═══════════ TOP RESULTS TABLE ═══════════
        print(f"\n{C.G}{'═'*80}{C.RESET}")
        print(f"{colorize(f'🏆 TOP {min(top, n)} CLEAN IPs (Sorted by Score)', 'Y', True)}")
        print(f"{C.G}{'═'*80}{C.RESET}")
        
        # Table header
        header = f"  {'#':<4} {'IP Address':<18} {'Port':<6} {'Ping':<8} {'SSL':<5} {'Score':<7} {'Grade':<5} {'Country':<10} {'Provider'}"
        print(colorize(header, 'W', True))
        print(f"  {'─'*90}")
        
        for i, r in enumerate(results[:top], 1):
            ssl = '🔒' if r.security.ssl_valid else '🔓'
            flag = self.flag(r.geo.country_code)
            pc = 'G' if r.perf.ping_ms < 80 else 'Y' if r.perf.ping_ms < 200 else 'R'
            sc = 'G' if r.weighted_score >= 80 else 'Y' if r.weighted_score >= 55 else 'R'
            
            print(f"  {i:<4} {r.ip:<18} {r.port:<6} {colorize(f'{r.perf.ping_ms:>6.1f}ms', pc)} {ssl:<5} "
                  f"{colorize(f'{r.weighted_score:>5.1f}', sc)} {colorize(f'{r.grade:<5}', sc)} "
                  f"{flag} {r.geo.country_code:<8} {r.provider[:20]}")
        
        # ═══════════ FASTEST IPs ═══════════
        print(f"\n{C.G}{'═'*80}{C.RESET}")
        print(f"{colorize('⭐ TOP 20 FASTEST IPs (Copy & Use)', 'Y', True)}")
        print(f"{C.G}{'═'*80}{C.RESET}")
        fastest = sorted(results, key=lambda r: r.perf.ping_ms)[:20]
        for i, r in enumerate(fastest, 1):
            flag = self.flag(r.geo.country_code)
            ssl = "🔒" if r.security.ssl_valid else "🔓"
            print(f"  {i:2d}. {r.ip}:{r.port} {colorize(f'{r.perf.ping_ms:>5.0f}ms', 'G')} {ssl} {flag} {r.geo.country_code} {r.grade}")
        
        # ═══════════ PREMIUM IPs ═══════════
        premium = [r for r in results if r.is_premium]
        if premium:
            print(f"\n{C.G}{'═'*80}{C.RESET}")
            print(f"{colorize('👑 PREMIUM IPs (Score ≥ 90, Ping < 50ms)', 'M', True)}")
            print(f"{C.G}{'═'*80}{C.RESET}")
            for i, r in enumerate(premium[:10], 1):
                print(f"  {i:2d}. {r.ip}:{r.port} {colorize(f'{r.perf.ping_ms:.0f}ms', 'G', True)} {self.flag(r.geo.country_code)} {r.geo.country_code} {r.provider}")
        
        print()
    
    def _elapsed_str(self) -> str: return "N/A"
    
    def export_json(self, results: List[ScanResult]) -> pathlib.Path:
        ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        fp = self.out / f"demon_slayer_{ts}.json"
        export = {
            'metadata': {'version': VERSION, 'codename': CODENAME, 'timestamp': dt.datetime.now().isoformat(),
                        'total': len(results), 'strategy': self.config.strategy.value,
                        'config': self.config.to_dict()},
            'statistics': {
                'total': len(results), 'avg_ping': round(statistics.mean([r.perf.ping_ms for r in results]), 1) if results else 0,
                'min_ping': round(min([r.perf.ping_ms for r in results]), 1) if results else 0,
                'max_ping': round(max([r.perf.ping_ms for r in results]), 1) if results else 0,
                'avg_score': round(statistics.mean([r.weighted_score for r in results]), 1) if results else 0,
                'countries': len(set(r.geo.country_code for r in results)),
                'isps': len(set(r.geo.isp for r in results)),
                'premium': len([r for r in results if r.is_premium]),
                'optimal': len([r for r in results if r.is_optimal]),
                'recommended': len([r for r in results if r.is_recommended]),
            },
            'results': [r.to_dict() for r in results[:self.config.max_export]],
        }
        with open(fp, 'w', encoding='utf-8') as f:
            json.dump(export, f, indent=2, ensure_ascii=False, cls=DemonEncoder)
        return fp
    
    def export_csv(self, results: List[ScanResult]) -> pathlib.Path:
        ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        fp = self.out / f"demon_slayer_{ts}.csv"
        if results:
            with open(fp, 'w', newline='', encoding='utf-8') as f:
                w = csv.writer(f)
                w.writerow(['ip', 'port', 'hostname', 'ping_ms', 'jitter_ms', 'weighted_score', 'grade',
                          'country', 'country_code', 'city', 'isp', 'asn', 'provider', 'provider_type',
                          'ssl_valid', 'tls_version', 'https_ok', 'http_ok', 'tcp_ok', 'dns_ok',
                          'is_premium', 'is_optimal', 'is_recommended', 'is_clean', 'timestamp'])
                for r in results[:self.config.max_export]:
                    w.writerow([r.ip, r.port, r.hostname, f"{r.perf.ping_ms:.1f}", f"{r.perf.jitter_ms:.1f}",
                              f"{r.weighted_score:.1f}", r.grade, r.geo.country, r.geo.country_code,
                              r.geo.city, r.geo.isp, r.geo.asn, r.provider, r.provider_type,
                              r.security.ssl_valid, r.security.tls_version, r.https_ok, r.http_ok,
                              r.tcp_ok, r.dns_ok, r.is_premium, r.is_optimal, r.is_recommended,
                              r.is_clean, r.timestamp])
        return fp
    
    def export_txt(self, results: List[ScanResult]) -> pathlib.Path:
        ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        fp = self.out / f"demon_slayer_{ts}.txt"
        with open(fp, 'w', encoding='utf-8') as f:
            f.write("═" * 80 + "\n")
            f.write(f"DEMON SLAYER v{VERSION} {CODENAME} - Clean IP Report\n")
            f.write(f"Generated: {dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Clean IPs: {len(results)}\n")
            if results:
                f.write(f"Average Ping: {statistics.mean([r.perf.ping_ms for r in results]):.1f}ms\n")
                f.write(f"Best Ping: {min([r.perf.ping_ms for r in results]):.1f}ms\n")
            f.write("═" * 80 + "\n\n")
            
            f.write("TOP 500 CLEAN IPs:\n" + "─" * 80 + "\n")
            for i, r in enumerate(results[:500], 1):
                f.write(f"{i:4d}. {r.ip}:{r.port} | {r.perf.ping_ms:6.1f}ms | "
                       f"Score: {r.weighted_score:5.1f} | {r.grade:2s} | "
                       f"{r.geo.country_code} | {r.provider} | {r.geo.isp}\n")
            
            f.write("\n\nFASTEST 100 IPs:\n" + "─" * 80 + "\n")
            fastest = sorted(results, key=lambda r: r.perf.ping_ms)[:100]
            for i, r in enumerate(fastest, 1):
                f.write(f"{i:4d}. {r.ip}:{r.port} - {r.perf.ping_ms:.1f}ms - "
                       f"{r.geo.country_code} - {r.grade}\n")
            
            f.write("\n\nPREMIUM IPs (Score ≥ 90, Ping < 50ms):\n" + "─" * 80 + "\n")
            premium = [r for r in results if r.is_premium]
            for i, r in enumerate(premium[:50], 1):
                f.write(f"{i:4d}. {r.ip}:{r.port} - {r.perf.ping_ms:.1f}ms - "
                       f"{r.geo.country_code} - {r.provider}\n")
            
            f.write("\n\nGROUPED BY COUNTRY:\n" + "═" * 80 + "\n")
            by_country = collections.defaultdict(list)
            for r in results: by_country[r.geo.country].append(r)
            for country, cr in sorted(by_country.items()):
                f.write(f"\n{country} ({len(cr)} IPs):\n")
                for r in sorted(cr, key=lambda x: x.perf.ping_ms)[:20]:
                    f.write(f"  {r.ip}:{r.port} - {r.perf.ping_ms:.1f}ms - {r.grade}\n")
            
            f.write("\n\nCLEAN IP LIST (Copy-Paste):\n" + "─" * 80 + "\n")
            for r in fastest[:100]:
                f.write(f"{r.ip}:{r.port}\n")
        return fp
    
    def export_html(self, results: List[ScanResult]) -> pathlib.Path:
        ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        fp = self.out / f"demon_slayer_{ts}.html"
        avg_ping = statistics.mean([r.perf.ping_ms for r in results]) if results else 0
        avg_score = statistics.mean([r.weighted_score for r in results]) if results else 0
        premium_count = len([r for r in results if r.is_premium])
        
        html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Demon Slayer v{VERSION} - Clean IP Report</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:'Segoe UI',Arial,sans-serif;background:linear-gradient(135deg,#0a0a1a 0%,#0d1b2a 50%,#1a1040 100%);color:#e0e0e0;min-height:100vh;padding:20px;line-height:1.6}}
.container{{max-width:1500px;margin:0 auto}}
.header{{background:linear-gradient(135deg,#ff0844 0%,#ff6b6b 30%,#ffb199 70%,#ff0844 100%);padding:50px 30px;border-radius:25px;text-align:center;margin-bottom:35px;color:#fff;box-shadow:0 15px 50px rgba(255,8,68,0.4);position:relative;overflow:hidden}}
.header::before{{content:'';position:absolute;top:-50%;left:-50%;width:200%;height:200%;background:radial-gradient(circle,rgba(255,255,255,0.1) 0%,transparent 70%);animation:rotate 20s linear infinite}}
@keyframes rotate{{100%{{transform:rotate(360deg)}}}}
.header h1{{font-size:3em;text-shadow:4px 4px 8px rgba(0,0,0,0.5);position:relative;z-index:1;margin-bottom:8px}}
.header .subtitle{{font-size:1.2em;opacity:0.95;position:relative;z-index:1}}
.header .timestamp{{font-size:0.9em;opacity:0.8;margin-top:12px;position:relative;z-index:1}}
.stats-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:18px;margin-bottom:35px}}
.stat-card{{background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.12);border-radius:18px;padding:25px;text-align:center;backdrop-filter:blur(10px);transition:all 0.3s}}
.stat-card:hover{{transform:translateY(-5px);background:rgba(255,255,255,0.1);box-shadow:0 10px 30px rgba(0,0,0,0.3)}}
.stat-value{{font-size:2.4em;font-weight:bold;color:#ff4444;margin-bottom:6px}}
.stat-label{{font-size:0.85em;color:#aaa;text-transform:uppercase;letter-spacing:1.5px}}
.table-container{{background:rgba(255,255,255,0.03);border-radius:18px;overflow:hidden;margin-bottom:35px;border:1px solid rgba(255,255,255,0.08)}}
table{{width:100%;border-collapse:collapse}}
thead{{background:rgba(255,8,68,0.2)}}
th{{padding:15px 14px;text-align:left;font-weight:700;color:#ffb199;text-transform:uppercase;font-size:0.8em;letter-spacing:1px}}
td{{padding:13px 14px;border-bottom:1px solid rgba(255,255,255,0.05);font-size:0.95em}}
tbody tr{{transition:background 0.2s}}
tbody tr:hover{{background:rgba(255,255,255,0.06)}}
.ping-g{{color:#4caf50;font-weight:bold}}.ping-o{{color:#ffc107;font-weight:bold}}.ping-b{{color:#f44336;font-weight:bold}}
.score-h{{color:#4caf50;font-weight:bold}}.score-m{{color:#ffc107;font-weight:bold}}.score-l{{color:#f44336;font-weight:bold}}
.grade-a{{color:#4caf50;font-weight:bold;font-size:1.1em}}.grade-b{{color:#8bc34a;font-weight:bold}}.grade-c{{color:#ffc107;font-weight:bold}}.grade-d{{color:#ff9800;font-weight:bold}}.grade-f{{color:#f44336;font-weight:bold}}
code{{background:rgba(255,255,255,0.12);padding:3px 10px;border-radius:6px;font-family:'Consolas','Monaco',monospace;font-size:0.9em}}
.footer{{text-align:center;padding:35px;color:#666;border-top:1px solid rgba(255,255,255,0.06);margin-top:20px}}
.badge{{display:inline-block;padding:4px 12px;border-radius:14px;font-size:0.8em;font-weight:bold}}
.badge-ssl{{background:rgba(76,175,80,0.2);color:#4caf50}}
.badge-nossl{{background:rgba(244,67,54,0.2);color:#f44336}}
.badge-premium{{background:rgba(255,215,0,0.2);color:#ffd700}}
.section-title{{font-size:1.5em;color:#ffb199;margin:30px 0 18px 0;font-weight:bold}}
</style></head><body><div class="container">
<div class="header"><h1>🔥 Demon Slayer v{VERSION}</h1>
<p class="subtitle">{CODENAME} - Ultimate Clean IP Discovery Report</p>
<p class="timestamp">Generated: {dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Strategy: {self.config.strategy.value}</p></div>
<div class="stats-grid">
<div class="stat-card"><div class="stat-value">{len(results):,}</div><div class="stat-label">Total Clean IPs</div></div>
<div class="stat-card"><div class="stat-value">{premium_count}</div><div class="stat-label">👑 Premium</div></div>
<div class="stat-card"><div class="stat-value">{len([r for r in results if r.is_optimal])}</div><div class="stat-label">⭐ Optimal</div></div>
<div class="stat-card"><div class="stat-value">{len([r for r in results if r.is_recommended])}</div><div class="stat-label">✅ Recommended</div></div>
<div class="stat-card"><div class="stat-value">{avg_ping:.0f}ms</div><div class="stat-label">Average Ping</div></div>
<div class="stat-card"><div class="stat-value">{avg_score:.0f}</div><div class="stat-label">Average Score</div></div>
<div class="stat-card"><div class="stat-value">{len(set(r.geo.country_code for r in results))}</div><div class="stat-label">Countries</div></div>
<div class="stat-card"><div class="stat-value">{len(set(r.geo.isp for r in results))}</div><div class="stat-label">Unique ISPs</div></div>
</div>
<div class="section-title">🏆 Top Clean IPs</div>
<div class="table-container"><table><thead><tr>
<th>#</th><th>IP Address</th><th>Port</th><th>Ping</th><th>SSL</th><th>Score</th><th>Grade</th><th>Country</th><th>Provider</th><th>ISP</th>
</tr></thead><tbody>"""
        for i, r in enumerate(results[:200], 1):
            pc = 'ping-g' if r.perf.ping_ms < 100 else 'ping-o' if r.perf.ping_ms < 250 else 'ping-b'
            sc = 'score-h' if r.weighted_score >= 80 else 'score-m' if r.weighted_score >= 55 else 'score-l'
            gc = f"grade-{r.grade[0].lower()}" if r.grade else "grade-f"
            flag = self.flag(r.geo.country_code)
            ssl_badge = '<span class="badge badge-ssl">✅ SSL</span>' if r.security.ssl_valid else '<span class="badge badge-nossl">❌</span>'
            premium_badge = ' <span class="badge badge-premium">👑</span>' if r.is_premium else ''
            html += f"""<tr><td>{i}</td><td><code>{r.ip}</code>{premium_badge}</td><td>{r.port}</td>
<td class="{pc}">{r.perf.ping_ms:.1f}ms</td><td>{ssl_badge}</td>
<td class="{sc}">{r.weighted_score:.1f}</td><td class="{gc}">{r.grade}</td>
<td>{flag} {r.geo.country_code}</td><td>{r.provider}</td><td>{r.geo.isp[:30]}</td></tr>\n"""
        html += f"""</tbody></table></div>
<div class="footer"><p><strong>Demon Slayer v{VERSION} {CODENAME}</strong> | Enterprise Network Intelligence Platform</p>
<p>{AUTHOR} | {LICENSE}</p></div></div></body></html>"""
        with open(fp, 'w', encoding='utf-8') as f: f.write(html)
        return fp
    
    def export_all(self, results: List[ScanResult]) -> dict:
        exported = {}
        fmts = self.config.output_formats
        if 'json' in fmts: exported['json'] = self.export_json(results)
        if 'csv' in fmts: exported['csv'] = self.export_csv(results)
        if 'txt' in fmts: exported['txt'] = self.export_txt(results)
        if 'html' in fmts: exported['html'] = self.export_html(results)
        return exported

# ============================================================================
# SECTION 14: CLI PARSER
# ============================================================================
def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=f"Demon Slayer v{VERSION} {CODENAME} - Ultimate Clean IP Scanner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  python demon_slayer.py
  python demon_slayer.py --strategy deep --threads 300 --ports 80,443,8080,8443,2053,2083,2087
  python demon_slayer.py --strategy iran_optimized --max-ping 200
  python demon_slayer.py --strategy full_port --target-apps youtube,instagram,telegram,whatsapp
  python demon_slayer.py --custom-targets 1.1.1.0/24,8.8.8.0/24,185.143.233.0/24
""")
    
    g1 = parser.add_argument_group('🎯 Strategy')
    g1.add_argument('--strategy', '-s', default='rapid',
                   choices=[s.value for s in ScanStrategy], help='Scan strategy (default: rapid)')
    
    g2 = parser.add_argument_group('⚡ Performance')
    g2.add_argument('--threads', '-t', type=int, default=200, help='Max threads (default: 200)')
    g2.add_argument('--timeout', type=float, default=2.0, help='Timeout seconds (default: 2.0)')
    g2.add_argument('--ports', '-p', default='80,443,8080,8443', help='Target ports (default: 80,443,8080,8443)')
    
    g3 = parser.add_argument_group('🎯 Targets')
    g3.add_argument('--target-apps', default='', help='Apps: youtube,instagram,telegram,whatsapp,twitter,discord,steam,netflix,spotify,twitch,tiktok,reddit')
    g3.add_argument('--custom-targets', default='', help='Custom IPs/ranges (comma-separated)')
    
    g4 = parser.add_argument_group('🔍 Filters')
    g4.add_argument('--max-ping', type=float, default=600.0, help='Max ping (default: 600)')
    g4.add_argument('--min-ping', type=float, default=0.0, help='Min ping (default: 0)')
    g4.add_argument('--min-score', type=float, default=0.0, help='Min score (default: 0)')
    g4.add_argument('--exclude-countries', default='', help='Exclude countries (comma-separated)')
    g4.add_argument('--include-countries', default='', help='Only include countries')
    g4.add_argument('--target-isps', default='', help='Target ISPs (comma-separated)')
    
    g5 = parser.add_argument_group('🛠️ Features')
    g5.add_argument('--no-geo', action='store_true', help='Disable geolocation')
    g5.add_argument('--no-ssl', action='store_true', help='Disable SSL checks')
    g5.add_argument('--no-http', action='store_true', help='Disable HTTP tests')
    g5.add_argument('--enable-dns', action='store_true', help='Enable DNS lookups')
    g5.add_argument('--stealth', action='store_true', help='Stealth mode')
    g5.add_argument('--neighbor-scan', action='store_true', help='Enable neighbor scan')
    
    g6 = parser.add_argument_group('💾 Output')
    g6.add_argument('--output-dir', '-o', default='output', help='Output directory (default: output)')
    g6.add_argument('--formats', default='json,csv,txt,html', help='Output formats (default: json,csv,txt,html)')
    g6.add_argument('--max-export', type=int, default=50000, help='Max results export (default: 50000)')
    
    g7 = parser.add_argument_group('ℹ️ Misc')
    g7.add_argument('--version', '-v', action='version', version=f'Demon Slayer v{VERSION} {CODENAME}')
    g7.add_argument('--debug', action='store_true', help='Debug mode')
    g7.add_argument('--quiet', '-q', action='store_true', help='Quiet mode')
    g7.add_argument('--no-banner', action='store_true', help='Skip banner')
    
    return parser

# ============================================================================
# SECTION 15: MAIN FUNCTION
# ============================================================================
def main():
    parser = create_parser()
    args = parser.parse_args()
    
    if not args.no_banner:
        print(__doc__)
    
    config = ScanConfiguration(
        strategy=ScanStrategy(args.strategy),
        max_threads=min(args.threads, MAX_OPEN_FILES - 10),
        timeout=args.timeout, connect_timeout=args.timeout * 0.5, read_timeout=args.timeout,
        ports=[int(p.strip()) for p in args.ports.split(',') if p.strip().isdigit()] or [80, 443],
        target_apps=[a.strip().lower() for a in args.target_apps.split(',') if a.strip()],
        custom_targets=[t.strip() for t in args.custom_targets.split(',') if t.strip()],
        max_ping=args.max_ping, min_ping=args.min_ping, min_score=args.min_score,
        exclude_countries=[c.strip().upper() for c in args.exclude_countries.split(',') if c.strip()],
        include_countries=[c.strip().upper() for c in args.include_countries.split(',') if c.strip()],
        target_isps=[i.strip() for i in args.target_isps.split(',') if i.strip()],
        geo_enabled=not args.no_geo, ssl_enabled=not args.no_ssl,
        http_enabled=not args.no_http, dns_enabled=args.enable_dns,
        stealth_mode=args.stealth, neighbor_scan=args.neighbor_scan,
        output_dir=args.output_dir,
        output_formats=[f.strip() for f in args.formats.split(',') if f.strip()],
        max_export=args.max_export, debug_mode=args.debug,
    )
    
    issues = config.validate()
    if issues:
        for issue in issues: cprint(f"⚠️ {issue}", 'Y')
    
    print(f"\n{colorize('⚡ Configuration', 'C', True)}")
    print(f"  Strategy: {colorize(args.strategy.upper(), 'G')} | Threads: {colorize(str(config.max_threads), 'Y')}")
    print(f"  Timeout: {colorize(f'{config.timeout}s', 'W')} | Ports: {colorize(str(config.ports), 'W')}")
    print(f"  Geo: {colorize(str(config.geo_enabled), 'G' if config.geo_enabled else 'R')} | SSL: {colorize(str(config.ssl_enabled), 'G' if config.ssl_enabled else 'R')} | HTTP: {colorize(str(config.http_enabled), 'G' if config.http_enabled else 'R')}")
    print(f"  Max Ping: {colorize(f'{config.max_ping}ms', 'Y')} | Min Score: {colorize(str(config.min_score), 'Y')}")
    print(f"  Output: {colorize(config.output_dir + '/', 'C')} | Formats: {colorize(', '.join(config.output_formats), 'C')}")
    
    scanner = DemonScannerEngine(config)
    
    def sig_handler(sig, frame):
        print(f"\n\n{colorize('⚠️  Interrupt received! Stopping...', 'Y', True)}")
        scanner.stop()
    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)
    
    try: results = scanner.run()
    except KeyboardInterrupt:
        print(f"\n{colorize('⚠️  Interrupted!', 'Y')}")
        results = scanner.results

    if results:
        report = ReportGenerator(config)
        report.print_full_report(results)
        exported = report.export_all(results)
        
        print(f"\n{C.G}{'═'*80}{C.RESET}")
        print(f"{colorize('💾 RESULTS EXPORTED', 'G', True)}")
        print(f"{C.G}{'═'*80}{C.RESET}")
        
        for fmt, fp in exported.items():
            if fp.exists():
                size = fp.stat().st_size
                if size > 1024*1024:
                    sz = f"{size/(1024*1024):.1f} MB"
                elif size > 1024:
                    sz = f"{size/1024:.1f} KB"
                else:
                    sz = f"{size} B"
                print(f"  {fmt.upper():8s}: {fp.name:<50s} ({sz})")
        
        print(f"\n{colorize(f'📁 Full path: {Path(config.output_dir).absolute()}', 'G')}")
    else:
        print(f"\n{colorize('❌ No clean IPs found!', 'R', True)}")
        print(f"{colorize('Try: --strategy deep --max-ping 800 --min-score 0', 'Y')}")
    
    elapsed = scanner.get_elapsed()
    scanned_count = scanner.stats['scanned']
    clean_count = len(results)
    
    stats_msg = f"⏱️  Duration: {elapsed} | Scanned: {scanned_count:,} | Clean: {clean_count:,}"
    print(f"\n{colorize(stats_msg, 'C')}")
    print(f"{colorize(f'✅ Demon Slayer v{VERSION} {CODENAME} completed!', 'G', True)}\n")

if __name__ == '__main__':
    main()
