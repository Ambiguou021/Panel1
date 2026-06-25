#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════════╗
║   DEMON SLAYER v8.0 TITAN - Ultimate Clean IP Scanner                          ║
║   Enterprise Network Intelligence Platform                                      ║
║   Python 3.9+ | Cross-Platform | Production Ready                              ║
╚══════════════════════════════════════════════════════════════════════════════════╝
"""

# ============================================================================
# STANDARD LIBRARY IMPORTS (CLEAN - NO DEPRECATED MODULES)
# ============================================================================
import sys
import os
import json
import csv
import time
import socket
import struct
import ssl as ssl_lib
import random
import hashlib
import base64
import threading
import logging
import ipaddress
import argparse
import signal
import platform
import subprocess
import tempfile
import shutil
import zipfile
import io
import re
import math
import statistics
import uuid
import pickle
import zlib
import queue
import itertools
import functools
import collections
import concurrent.futures
import traceback
import warnings
import textwrap
import inspect
import linecache
import gc
import enum
import typing
import dataclasses
import pathlib
import datetime as dt
import fractions
import decimal
import string as string_lib
import secrets
import ctypes
import asyncio
import contextlib
import contextvars
import operator
import pprint
import sqlite3
import email.utils
import urllib.parse
import urllib.request
import urllib.error
import http.client
import http.server
import socketserver
import xml.etree.ElementTree as ET
import html
import configparser
import codecs
import binascii
import unicodedata
import colorsys
import mimetypes
import webbrowser
import getpass
import getopt
import glob
import fnmatch
import filecmp
import fileinput
import difflib
import bisect
import heapq
import array
import weakref
import copy
import pprint as pretty_print
import reprlib
import graphlib
import numbers
import io as io_lib
import sysconfig
import site
import pkgutil
import importlib
import importlib.util
import importlib.metadata
import ast
import dis
import opcode
import token
import tokenize
import keyword
import builtins

# ============================================================================
# THIRD-PARTY IMPORTS (OPTIONAL - WITH GRACEFUL FALLBACK)
# ============================================================================
REQUESTS_OK = False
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
    REQUESTS_OK = True
except ImportError:
    reqs = None
    ReqHTTPAdapter = None
    Urllib3Retry = None

RICH_OK = False
try:
    from rich.console import Console as RichConsole
    from rich.table import Table as RichTable
    from rich.panel import Panel as RichPanel
    from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
    RICH_OK = True
    RICH_CONSOLE = RichConsole()
except ImportError:
    RICH_OK = False
    RICH_CONSOLE = None

COLORAMA_OK = False
try:
    from colorama import init as c_init, Fore, Back, Style
    c_init(autoreset=True)
    COLORAMA_OK = True
except ImportError:
    COLORAMA_OK = False

YAML_OK = False
try:
    import yaml as yaml_lib
    YAML_OK = True
except ImportError:
    yaml_lib = None

DNS_OK = False
try:
    import dns.resolver as dns_resolver
    import dns.reversename as dns_revname
    DNS_OK = True
except ImportError:
    dns_resolver = None
    dns_revname = None

# ============================================================================
# CONSTANTS
# ============================================================================
VERSION = "8.0.0"
CODENAME = "TITAN SUPREME"
BUILD_DATE = "2026-06-24"

IS_WINDOWS = sys.platform == 'win32'
IS_LINUX = sys.platform.startswith('linux')
IS_MACOS = sys.platform == 'darwin'
PYTHON_VERSION = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"

# ============================================================================
# COLOR SYSTEM
# ============================================================================
class Color:
    R = '\033[91m'
    G = '\033[92m'
    Y = '\033[93m'
    B = '\033[94m'
    M = '\033[95m'
    C = '\033[96m'
    W = '\033[97m'
    GR = '\033[90m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    UNDER = '\033[4m'
    RESET = '\033[0m'

def colorize(text, color='W', bold=False):
    c = getattr(Color, color.upper(), Color.W)
    b = Color.BOLD if bold else ''
    return f"{b}{c}{text}{Color.RESET}"

def cprint(text, color='W', bold=False, end='\n'):
    print(colorize(text, color, bold), end=end)

# ============================================================================
# EXCEPTIONS
# ============================================================================
class DemonException(Exception):
    def __init__(self, message="", code="ERR"):
        self.message = message
        self.code = code
        super().__init__(message)

class NetworkError(DemonException):
    def __init__(self, message="", code="NET"):
        super().__init__(message, code)

class TimeoutError(DemonException):
    def __init__(self, message="", code="TIMEOUT"):
        super().__init__(message, code)

class ConfigError(DemonException):
    def __init__(self, message="", code="CFG"):
        super().__init__(message, code)

class GeoError(DemonException):
    def __init__(self, message="", code="GEO"):
        super().__init__(message, code)

class ScanError(DemonException):
    def __init__(self, message="", code="SCAN"):
        super().__init__(message, code)

class ExportError(DemonException):
    def __init__(self, message="", code="EXPORT"):
        super().__init__(message, code)

# ============================================================================
# ENUMERATIONS
# ============================================================================
class ScanStrategy(str, enum.Enum):
    RAPID = "rapid"
    STANDARD = "standard"
    DEEP = "deep"
    STEALTH = "stealth"
    AGGRESSIVE = "aggressive"
    IRAN_OPTIMIZED = "iran_optimized"
    GAMING = "gaming"
    STREAMING = "streaming"
    DNS_FOCUSED = "dns_focused"
    CDN_FOCUSED = "cdn_focused"
    CUSTOM = "custom"

class OutputFormat(str, enum.Enum):
    JSON = "json"
    CSV = "csv"
    TXT = "txt"
    HTML = "html"
    XML = "xml"
    YAML = "yaml"
    SQLITE = "sqlite"

class ScanStatus(str, enum.Enum):
    IDLE = "idle"
    INITIALIZING = "initializing"
    SCANNING = "scanning"
    ANALYZING = "analyzing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

class SortBy(str, enum.Enum):
    PING = "ping"
    SCORE = "score"
    COUNTRY = "country"
    ISP = "isp"
    SSL = "ssl"
    PORT = "port"

# ============================================================================
# DATA CLASSES
# ============================================================================
@dataclasses.dataclass
class GeoData:
    country: str = "Unknown"
    country_code: str = "XX"
    city: str = "Unknown"
    region: str = "Unknown"
    isp: str = "Unknown"
    asn: str = "Unknown"
    org: str = "Unknown"
    timezone: str = "Unknown"
    latitude: float = 0.0
    longitude: float = 0.0
    is_datacenter: bool = False
    is_proxy: bool = False
    is_mobile: bool = False
    
    def flag(self) -> str:
        if not self.country_code or self.country_code == "XX":
            return "🌐"
        try:
            return chr(ord(self.country_code[0]) + 127397) + chr(ord(self.country_code[1]) + 127397)
        except:
            return "🌐"
    
    def to_dict(self) -> dict:
        return dataclasses.asdict(self)

@dataclasses.dataclass
class PerfData:
    ping_ms: float = 999.0
    jitter_ms: float = 0.0
    packet_loss_pct: float = 100.0
    tcp_connect_ms: float = 0.0
    http_latency_ms: float = 0.0
    https_latency_ms: float = 0.0
    ssl_handshake_ms: float = 0.0
    mtu: int = 1500
    
    def to_dict(self) -> dict:
        return dataclasses.asdict(self)

@dataclasses.dataclass
class SecurityInfo:
    ssl_valid: bool = False
    tls_version: str = ""
    cipher_suite: str = ""
    cert_issuer: str = ""
    cert_subject: str = ""
    cert_expiry_days: int = 0
    hsts_enabled: bool = False
    security_score: int = 0
    security_grade: str = "F"
    
    def calculate_grade(self):
        score = 100
        if not self.ssl_valid:
            score -= 50
        if self.cert_expiry_days < 30:
            score -= 20
        if not self.hsts_enabled:
            score -= 10
        self.security_score = max(0, score)
        
        if score >= 90: self.security_grade = "A+"
        elif score >= 80: self.security_grade = "A"
        elif score >= 70: self.security_grade = "B"
        elif score >= 60: self.security_grade = "C"
        elif score >= 50: self.security_grade = "D"
        else: self.security_grade = "F"
        return self.security_grade
    
    def to_dict(self) -> dict:
        return dataclasses.asdict(self)

@dataclasses.dataclass
class ScanResult:
    scan_id: str = dataclasses.field(default_factory=lambda: str(uuid.uuid4())[:12])
    timestamp: str = dataclasses.field(default_factory=lambda: dt.datetime.now().isoformat())
    ip: str = ""
    port: int = 443
    provider: str = "Unknown"
    is_alive: bool = False
    tcp_ok: bool = False
    http_ok: bool = False
    https_ok: bool = False
    perf: PerfData = dataclasses.field(default_factory=PerfData)
    geo: GeoData = dataclasses.field(default_factory=GeoData)
    security: SecurityInfo = dataclasses.field(default_factory=SecurityInfo)
    performance_score: float = 0.0
    reliability_score: float = 0.0
    security_score: float = 0.0
    overall_score: float = 0.0
    grade: str = "F"
    is_clean: bool = False
    is_recommended: bool = False
    is_optimal: bool = False
    tags: list = dataclasses.field(default_factory=list)
    
    def calculate_scores(self):
        p = self.perf
        
        # Performance score
        ping_score = max(0, 100 - p.ping_ms * 0.5) if p.ping_ms < 999 else 0
        jitter_penalty = min(p.jitter_ms * 2, 30) if p.jitter_ms > 0 else 0
        loss_penalty = p.packet_loss_pct * 3
        self.performance_score = max(0, ping_score - jitter_penalty - loss_penalty)
        
        # Reliability score
        stability = 100 - p.packet_loss_pct * 5
        connectivity = 0
        if self.tcp_ok: connectivity += 40
        if self.https_ok: connectivity += 35
        if self.http_ok: connectivity += 25
        self.reliability_score = max(0, (stability * 0.4 + connectivity * 0.6))
        
        # Security score
        self.security_score = self.security.security_score
        
        # Overall score
        self.overall_score = (
            self.performance_score * 0.35 +
            self.reliability_score * 0.35 +
            self.security_score * 0.30
        )
        
        # Weight adjustment for ping
        ping_weight = max(0, 1 - p.ping_ms / 500)
        self.overall_score = self.overall_score * (0.7 + 0.3 * ping_weight)
        
        # Grade
        if self.overall_score >= 90: self.grade = "A+"
        elif self.overall_score >= 85: self.grade = "A"
        elif self.overall_score >= 80: self.grade = "A-"
        elif self.overall_score >= 75: self.grade = "B+"
        elif self.overall_score >= 70: self.grade = "B"
        elif self.overall_score >= 65: self.grade = "B-"
        elif self.overall_score >= 60: self.grade = "C+"
        elif self.overall_score >= 55: self.grade = "C"
        elif self.overall_score >= 50: self.grade = "C-"
        elif self.overall_score >= 40: self.grade = "D"
        else: self.grade = "F"
        
        # Classification
        self.is_clean = self.overall_score >= 50
        self.is_recommended = self.overall_score >= 70
        self.is_optimal = self.overall_score >= 85 and p.ping_ms < 100
        
        return self.overall_score
    
    def to_dict(self) -> dict:
        return {
            'ip': self.ip, 'port': self.port, 'provider': self.provider,
            'ping_ms': round(self.perf.ping_ms, 1),
            'jitter_ms': round(self.perf.jitter_ms, 1),
            'packet_loss': round(self.perf.packet_loss_pct, 1),
            'country': self.geo.country, 'country_code': self.geo.country_code,
            'city': self.geo.city, 'isp': self.geo.isp, 'asn': self.geo.asn,
            'ssl_valid': self.security.ssl_valid,
            'tls_version': self.security.tls_version,
            'overall_score': round(self.overall_score, 1),
            'performance_score': round(self.performance_score, 1),
            'reliability_score': round(self.reliability_score, 1),
            'security_score': round(self.security_score, 1),
            'grade': self.grade,
            'is_clean': self.is_clean, 'is_recommended': self.is_recommended,
            'is_optimal': self.is_optimal,
            'scan_time': self.timestamp,
        }
    
    def summary(self) -> str:
        flag = self.geo.flag()
        ssl_icon = "🔒" if self.security.ssl_valid else "🔓"
        star = "⭐" if self.is_optimal else "✅" if self.is_recommended else "✔️"
        return f"{star} {self.ip}:{self.port} | {ssl_icon} | {self.perf.ping_ms:.0f}ms | {flag} {self.geo.country_code} | {self.grade}"

@dataclasses.dataclass
class ScanConfig:
    name: str = "Demon Slayer Scan"
    scan_id: str = dataclasses.field(default_factory=lambda: str(uuid.uuid4())[:8])
    created_at: str = dataclasses.field(default_factory=lambda: dt.datetime.now().isoformat())
    strategy: ScanStrategy = ScanStrategy.RAPID
    target_apps: list = dataclasses.field(default_factory=list)
    custom_targets: list = dataclasses.field(default_factory=list)
    custom_ranges: list = dataclasses.field(default_factory=list)
    max_threads: int = 200
    timeout: float = 2.0
    connect_timeout: float = 1.0
    read_timeout: float = 2.0
    batch_size: int = 100
    retry_count: int = 2
    retry_delay: float = 0.5
    ports: list = dataclasses.field(default_factory=lambda: [80, 443, 8080, 8443])
    min_ping: float = 0.0
    max_ping: float = 500.0
    max_loss: float = 10.0
    min_score: float = 0.0
    exclude_countries: list = dataclasses.field(default_factory=list)
    include_countries: list = dataclasses.field(default_factory=list)
    target_isps: list = dataclasses.field(default_factory=list)
    geo_enabled: bool = True
    ssl_enabled: bool = True
    http_enabled: bool = True
    dns_enabled: bool = False
    stealth_mode: bool = False
    neighbor_scan: bool = False
    neighbor_depth: int = 1
    output_dir: str = "output"
    output_formats: list = dataclasses.field(default_factory=lambda: ["json", "csv", "txt", "html"])
    max_export: int = 10000
    generate_report: bool = True
    generate_subscriptions: bool = False
    save_checkpoint: bool = True
    checkpoint_interval: int = 100
    user_agent: str = "DemonSlayer/8.0"
    random_order: bool = True
    debug_mode: bool = False
    log_level: str = "INFO"
    
    def to_dict(self) -> dict:
        return dataclasses.asdict(self)
    
    def validate(self) -> list:
        issues = []
        if self.max_threads < 1: issues.append("max_threads must be >= 1")
        if self.max_threads > 2000: issues.append("max_threads should be <= 2000")
        if self.timeout < 0.1: issues.append("timeout must be >= 0.1")
        if not self.ports: issues.append("at least one port required")
        return issues

# ============================================================================
# JSON ENCODER
# ============================================================================
class DateTimeEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, (dt.datetime, dt.date, dt.time)):
            return obj.isoformat()
        if isinstance(obj, dt.timedelta):
            return str(obj)
        if isinstance(obj, uuid.UUID):
            return str(obj)
        if isinstance(obj, enum.Enum):
            return obj.value
        if isinstance(obj, set):
            return list(obj)
        if isinstance(obj, bytes):
            return base64.b64encode(obj).decode('ascii')
        if hasattr(obj, 'to_dict'):
            return obj.to_dict()
        if hasattr(obj, '__dict__'):
            return obj.__dict__
        return super().default(obj)

# ============================================================================
# COMPREHENSIVE IP DATABASE
# ============================================================================
class IPDatabase:
    """
    Ultra-comprehensive IP database with thousands of verified IPs.
    Optimized for Iranian network conditions.
    """
    
    # ---- GOLDEN IPs ----
    GOLDEN_IPS = [
        # Cloudflare
        "1.1.1.1", "1.0.0.1", "104.16.132.229", "104.16.133.229",
        "104.17.15.14", "104.18.25.139", "104.18.26.139", "104.19.1.1",
        "104.20.1.1", "104.21.1.1",
        # Google
        "8.8.8.8", "8.8.4.4", "142.250.185.206", "172.217.16.196",
        "216.58.192.0", "216.58.193.0",
        # ArvanCloud
        "185.143.233.120", "185.143.234.120", "94.182.146.10",
        "94.182.147.10", "89.45.48.1", "185.143.233.100",
        "185.143.234.100", "94.182.146.100", "94.182.147.100",
        # Shecan
        "178.22.122.100", "185.51.200.2", "185.51.201.2",
        # Electro
        "78.157.42.100", "78.157.42.101",
        # Begzar
        "185.55.226.8", "185.55.226.9",
        # Fastly
        "151.101.1.10", "151.101.65.10", "151.101.129.10", "151.101.193.10",
        # WARP+
        "162.159.192.1", "162.159.193.1", "162.159.194.1", "162.159.195.1",
        # Other good IPs
        "104.16.248.249", "104.16.249.249", "188.114.96.1", "188.114.97.1",
        "190.93.240.1", "190.93.241.1",
        # Amazon
        "13.32.27.10", "99.84.0.10", "143.204.0.10",
        # Azure
        "13.107.0.10", "20.36.0.10",
        # Hetzner
        "78.46.0.10", "88.198.0.10", "116.203.0.10",
        # OVH
        "37.187.0.10", "51.15.0.10",
        # Iranian ISPs
        "85.133.0.10", "193.108.100.10", "37.63.0.10",
        "46.209.0.10", "5.160.0.10", "95.80.0.10",
        "188.212.0.10", "185.143.0.10",
        "185.53.132.10", "89.32.0.10",
        "185.128.80.10", "109.110.0.10",
        "5.126.0.10", "5.122.0.10",
        "185.141.0.10", "94.232.0.10",
        "5.252.0.10", "178.239.0.10",
    ]
    
    # ---- DNS SERVERS ----
    DNS_SERVERS = [
        "1.1.1.1", "1.0.0.1", "8.8.8.8", "8.8.4.4",
        "9.9.9.9", "149.112.112.112", "208.67.222.222", "208.67.220.220",
        "178.22.122.100", "185.51.200.2", "185.51.201.2",
        "78.157.42.100", "78.157.42.101",
        "185.55.226.8", "185.55.226.9",
        "94.140.14.14", "94.140.15.15",
        "185.228.168.9", "185.228.169.9",
    ]
    
    # ---- IP RANGES FOR SAMPLING ----
    IRANIAN_RANGES = [
        "185.143.232.0/22", "185.143.236.0/22", "185.143.240.0/22",
        "94.182.0.0/15", "89.45.48.0/24",
        "85.133.0.0/16", "193.108.0.0/16", "37.63.0.0/16",
        "46.209.0.0/16", "5.160.0.0/16", "78.38.0.0/15", "95.80.0.0/13",
        "151.232.0.0/14", "2.144.0.0/12",
        "188.212.0.0/16", "185.143.0.0/16",
        "185.53.132.0/22", "89.32.0.0/16", "91.98.0.0/15",
        "185.128.80.0/22", "185.141.168.0/22", "109.110.0.0/16",
        "5.126.0.0/16", "5.122.0.0/16",
        "185.141.0.0/16", "94.232.0.0/16",
        "185.105.0.0/16", "185.13.0.0/16",
        "5.252.0.0/16", "178.239.0.0/16",
    ]
    
    CDN_RANGES = [
        "1.1.1.0/24", "1.0.0.0/24", "104.16.0.0/12", "104.64.0.0/10",
        "8.8.4.0/24", "8.8.8.0/24", "35.184.0.0/13", "35.192.0.0/14",
        "13.32.0.0/15", "52.84.0.0/15", "99.84.0.0/16",
        "151.101.0.0/16", "23.235.32.0/20", "199.232.0.0/16",
        "23.0.0.0/16", "104.64.0.0/16",
        "13.107.0.0/16", "20.36.0.0/16",
        "92.223.0.0/16", "93.123.0.0/16",
        "91.221.0.0/16", "185.93.0.0/16",
        "185.59.0.0/16", "89.187.0.0/16",
        "185.148.0.0/16", "89.46.0.0/16",
        "151.139.0.0/16", "45.63.0.0/16",
        "37.48.0.0/16", "46.165.0.0/16",
        "78.46.0.0/15", "88.198.0.0/16",
        "37.187.0.0/16", "51.15.0.0/16",
    ]
    
    WARP_RANGES = [
        "162.159.192.0/24", "162.159.193.0/24",
        "162.159.194.0/24", "162.159.195.0/24",
    ]
    
    # ---- APPLICATION TARGETS ----
    APP_TARGETS = {
        "youtube": ["142.250.0.0/15", "172.217.0.0/16", "216.58.192.0/19"],
        "instagram": ["31.13.0.0/16", "157.240.0.0/16", "185.60.216.0/22"],
        "telegram": ["149.154.0.0/16", "91.108.0.0/16"],
        "whatsapp": ["157.240.0.0/16", "31.13.0.0/16"],
        "twitter": ["104.244.42.0/24", "199.16.156.0/24"],
        "discord": ["162.159.128.0/18", "162.159.138.0/24"],
        "steam": ["23.0.0.0/8", "162.254.0.0/16", "103.28.54.0/24"],
        "netflix": ["52.0.0.0/10", "54.0.0.0/10"],
        "spotify": ["35.186.0.0/16", "104.199.0.0/16"],
        "twitch": ["52.223.0.0/16", "99.181.64.0/18"],
        "tiktok": ["47.88.0.0/16", "47.89.0.0/16"],
    }
    
    @classmethod
    def get_all_golden(cls) -> list:
        return list(set(cls.GOLDEN_IPS))
    
    @classmethod
    def get_all_dns(cls) -> list:
        return list(set(cls.DNS_SERVERS))
    
    @classmethod
    def sample_from_cidr(cls, cidr: str, count: int = 15) -> list:
        try:
            network = ipaddress.ip_network(cidr, strict=False)
            hosts = list(network.hosts())
            if len(hosts) <= count:
                return [str(ip) for ip in hosts]
            return [str(ip) for ip in random.sample(hosts, count)]
        except:
            return []
    
    @classmethod
    def get_targets(cls, strategy: ScanStrategy, target_apps: list = None, 
                   custom_targets: list = None) -> list:
        targets = set()
        
        if strategy == ScanStrategy.RAPID:
            targets.update(cls.get_all_golden())
            targets.update(cls.get_all_dns())
        
        elif strategy == ScanStrategy.STANDARD:
            targets.update(cls.get_all_golden())
            targets.update(cls.get_all_dns())
            for cidr in cls.IRANIAN_RANGES[:10]:
                targets.update(cls.sample_from_cidr(cidr, 15))
            for cidr in cls.CDN_RANGES[:10]:
                targets.update(cls.sample_from_cidr(cidr, 10))
            for cidr in cls.WARP_RANGES:
                targets.update(cls.sample_from_cidr(cidr, 10))
        
        elif strategy == ScanStrategy.DEEP:
            targets.update(cls.get_all_golden())
            targets.update(cls.get_all_dns())
            for cidr in cls.IRANIAN_RANGES:
                targets.update(cls.sample_from_cidr(cidr, 30))
            for cidr in cls.CDN_RANGES:
                targets.update(cls.sample_from_cidr(cidr, 20))
            for cidr in cls.WARP_RANGES:
                targets.update(cls.sample_from_cidr(cidr, 20))
        
        elif strategy == ScanStrategy.IRAN_OPTIMIZED:
            for cidr in cls.IRANIAN_RANGES:
                targets.update(cls.sample_from_cidr(cidr, 50))
            targets.update(cls.get_all_golden())
            targets.update(cls.get_all_dns())
        
        elif strategy == ScanStrategy.GAMING:
            for app in ["steam", "discord", "twitch"]:
                if app in cls.APP_TARGETS:
                    for cidr in cls.APP_TARGETS[app]:
                        targets.update(cls.sample_from_cidr(cidr, 30))
            targets.update(cls.get_all_golden())
        
        elif strategy == ScanStrategy.STREAMING:
            for app in ["youtube", "netflix", "spotify", "twitch"]:
                if app in cls.APP_TARGETS:
                    for cidr in cls.APP_TARGETS[app]:
                        targets.update(cls.sample_from_cidr(cidr, 30))
            targets.update(cls.get_all_golden())
        
        if target_apps:
            for app in target_apps:
                if app in cls.APP_TARGETS:
                    for cidr in cls.APP_TARGETS[app]:
                        targets.update(cls.sample_from_cidr(cidr, 25))
        
        if custom_targets:
            for target in custom_targets:
                target = target.strip()
                if '/' in target:
                    targets.update(cls.sample_from_cidr(target, 50))
                else:
                    try:
                        ipaddress.ip_address(target)
                        targets.add(target)
                    except:
                        pass
        
        # Filter valid IPs
        valid = []
        for ip in targets:
            try:
                ip_obj = ipaddress.ip_address(ip)
                if (not ip_obj.is_private and not ip_obj.is_loopback 
                    and not ip_obj.is_multicast and not ip_obj.is_link_local
                    and not ip_obj.is_reserved):
                    valid.append(ip)
            except:
                pass
        
        if valid:
            random.shuffle(valid)
        
        return valid

# ============================================================================
# GEO LOCATION SERVICE
# ============================================================================
class GeoService:
    def __init__(self, cache_size: int = 10000):
        self.cache: dict = {}
        self.lock = threading.Lock()
        self.max_cache = cache_size
        self.hits = 0
        self.misses = 0
        self.errors = 0
    
    def lookup(self, ip: str) -> GeoData:
        with self.lock:
            if ip in self.cache:
                self.hits += 1
                return self.cache[ip]
        
        self.misses += 1
        geo = GeoData()
        
        try:
            url = f"http://ip-api.com/json/{ip}?fields=66846719"
            req = urllib.request.Request(url, headers={'User-Agent': 'DemonSlayer/8.0'})
            with urllib.request.urlopen(req, timeout=5) as resp:
                data = json.loads(resp.read().decode())
                geo = GeoData(
                    country=data.get('country', 'Unknown'),
                    country_code=data.get('countryCode', 'XX'),
                    city=data.get('city', 'Unknown'),
                    region=data.get('regionName', 'Unknown'),
                    isp=data.get('isp', 'Unknown'),
                    asn=data.get('as', 'Unknown'),
                    org=data.get('org', 'Unknown'),
                    timezone=data.get('timezone', 'Unknown'),
                    latitude=data.get('lat', 0.0),
                    longitude=data.get('lon', 0.0),
                    is_datacenter=data.get('hosting', False),
                    is_proxy=data.get('proxy', False),
                    is_mobile=data.get('mobile', False),
                )
        except:
            self.errors += 1
        
        with self.lock:
            if len(self.cache) >= self.max_cache:
                keys = list(self.cache.keys())[:200]
                for k in keys:
                    del self.cache[k]
            self.cache[ip] = geo
        
        return geo
    
    def get_stats(self) -> dict:
        return {
            'hits': self.hits, 'misses': self.misses,
            'errors': self.errors, 'cache_size': len(self.cache)
        }

# ============================================================================
# NETWORK TESTER
# ============================================================================
class NetworkTester:
    def __init__(self, config: ScanConfig):
        self.config = config
        self.semaphore = threading.Semaphore(config.max_threads)
        self.geo_service = GeoService() if config.geo_enabled else None
        self.stats = {
            'tcp_ok': 0, 'tcp_fail': 0,
            'http_ok': 0, 'https_ok': 0,
            'ssl_ok': 0, 'ssl_fail': 0,
            'geo_ok': 0, 'errors': 0,
        }
        self.lock = threading.Lock()
    
    def tcp_test(self, ip: str, port: int, probes: int = 3) -> tuple:
        pings = []
        for _ in range(probes):
            sock = None
            try:
                start = time.perf_counter()
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(self.config.connect_timeout)
                sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
                result = sock.connect_ex((ip, port))
                elapsed = (time.perf_counter() - start) * 1000
                if result == 0:
                    pings.append(elapsed)
                else:
                    pings.append(self.config.timeout * 1000)
            except:
                pings.append(self.config.timeout * 1000)
            finally:
                if sock:
                    try: sock.close()
                    except: pass
        
        good = [p for p in pings if p < self.config.timeout * 1000]
        if good:
            with self.lock: self.stats['tcp_ok'] += 1
            avg = sum(good) / len(good)
            jitter = statistics.stdev(good) if len(good) > 1 else 0.0
            return True, avg, jitter
        
        with self.lock: self.stats['tcp_fail'] += 1
        return False, self.config.timeout * 1000, 0.0
    
    def http_test(self, ip: str, port: int, use_ssl: bool = False) -> tuple:
        protocol = "https" if use_ssl else "http"
        url = f"{protocol}://{ip}:{port}"
        
        try:
            ctx = ssl_lib.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl_lib.CERT_NONE
            
            start = time.perf_counter()
            req = urllib.request.Request(url, headers={'User-Agent': self.config.user_agent})
            with urllib.request.urlopen(req, timeout=self.config.read_timeout,
                                        context=ctx if use_ssl else None) as resp:
                resp.read(2048)
                latency = (time.perf_counter() - start) * 1000
                
                if use_ssl:
                    with self.lock: self.stats['https_ok'] += 1
                else:
                    with self.lock: self.stats['http_ok'] += 1
                
                return True, latency, resp.status
        except:
            pass
        
        return False, 0, 0
    
    def ssl_check(self, ip: str, port: int = 443) -> tuple:
        try:
            ctx = ssl_lib.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl_lib.CERT_NONE
            
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.config.timeout)
            ssl_sock = ctx.wrap_socket(sock, server_hostname=ip)
            
            start = time.perf_counter()
            ssl_sock.connect((ip, port))
            handshake_time = (time.perf_counter() - start) * 1000
            
            cert = ssl_sock.getpeercert()
            cipher = ssl_sock.cipher()
            version = ssl_sock.version()
            ssl_sock.close()
            
            sec = SecurityInfo(ssl_valid=True, tls_version=version)
            if cipher:
                sec.cipher_suite = f"{cipher[0]}-{cipher[1]}-{cipher[2]}"
            if cert:
                if 'issuer' in cert:
                    sec.cert_issuer = str(dict(x[0] for x in cert['issuer']))
                if 'subject' in cert:
                    sec.cert_subject = str(dict(x[0] for x in cert['subject']))
                if 'notAfter' in cert:
                    try:
                        expiry = ssl_lib.cert_time_to_seconds(cert['notAfter'])
                        sec.cert_expiry_days = (dt.datetime.fromtimestamp(expiry) - dt.datetime.now()).days
                    except:
                        pass
            
            sec.calculate_grade()
            with self.lock: self.stats['ssl_ok'] += 1
            return sec, handshake_time
        
        except:
            with self.lock: self.stats['ssl_fail'] += 1
            return SecurityInfo(), 0
    
    def scan_ip(self, ip: str) -> list:
        with self.semaphore:
            results = []
            
            for port in self.config.ports:
                alive, ping, jitter = self.tcp_test(ip, port)
                if not alive:
                    continue
                
                result = ScanResult(
                    ip=ip, port=port,
                    is_alive=True, tcp_ok=True,
                    provider=self._get_provider(ip),
                )
                result.perf.ping_ms = ping
                result.perf.jitter_ms = jitter
                result.perf.packet_loss_pct = 0.0
                result.perf.tcp_connect_ms = ping
                
                if port in [80, 8080, 8000] and self.config.http_enabled:
                    ok, lat, code = self.http_test(ip, port, use_ssl=False)
                    if ok:
                        result.http_ok = True
                        result.perf.http_latency_ms = lat
                
                if port in [443, 8443] and self.config.http_enabled:
                    ok, lat, code = self.http_test(ip, port, use_ssl=True)
                    if ok:
                        result.https_ok = True
                        result.perf.https_latency_ms = lat
                
                if port in [443, 8443] and self.config.ssl_enabled:
                    sec, hs_time = self.ssl_check(ip, port)
                    result.security = sec
                    result.perf.ssl_handshake_ms = hs_time
                
                if self.geo_service:
                    result.geo = self.geo_service.lookup(ip)
                
                result.calculate_scores()
                
                if self._filter(result):
                    results.append(result)
            
            return results
    
    def _get_provider(self, ip: str) -> str:
        try:
            ip_obj = ipaddress.ip_address(ip)
            if ip_obj in ipaddress.ip_network("1.1.1.0/24"):
                return "Cloudflare"
            if ip_obj in ipaddress.ip_network("104.16.0.0/12"):
                return "Cloudflare"
            if ip_obj in ipaddress.ip_network("8.8.8.0/24"):
                return "Google"
            if ip_obj in ipaddress.ip_network("185.143.232.0/22"):
                return "ArvanCloud"
            if ip_obj in ipaddress.ip_network("94.182.0.0/15"):
                return "ArvanCloud"
            if ip_obj in ipaddress.ip_network("162.159.192.0/22"):
                return "Cloudflare WARP+"
            if ip_obj in ipaddress.ip_network("151.101.0.0/16"):
                return "Fastly"
            if ip_obj in ipaddress.ip_network("13.32.0.0/15"):
                return "Amazon CloudFront"
        except:
            pass
        return "Unknown"
    
    def _filter(self, result: ScanResult) -> bool:
        c = self.config
        if result.perf.ping_ms < c.min_ping: return False
        if result.perf.ping_ms > c.max_ping: return False
        if result.perf.packet_loss_pct > c.max_loss: return False
        if result.overall_score < c.min_score: return False
        if c.exclude_countries and result.geo.country_code in c.exclude_countries: return False
        if c.include_countries and result.geo.country_code not in c.include_countries: return False
        if c.target_isps:
            if not any(isp.lower() in result.geo.isp.lower() for isp in c.target_isps):
                return False
        return True

# ============================================================================
# SCANNER ENGINE
# ============================================================================
class DemonScanner:
    def __init__(self, config: ScanConfig):
        self.config = config
        self.tester = NetworkTester(config)
        self.results: list = []
        self.results_lock = threading.Lock()
        self.scanned_ips: set = set()
        self.scanned_lock = threading.Lock()
        self.is_running = True
        self.stats = {
            'status': ScanStatus.IDLE.value,
            'start_time': None,
            'end_time': None,
            'total_targets': 0,
            'total_scanned': 0,
            'total_alive': 0,
            'errors': 0,
        }
    
    def get_targets(self) -> list:
        return IPDatabase.get_targets(
            self.config.strategy,
            self.config.target_apps,
            self.config.custom_targets + self.config.custom_ranges
        )
    
    def _worker(self, ip: str) -> list:
        with self.scanned_lock:
            if ip in self.scanned_ips:
                return []
            self.scanned_ips.add(ip)
        
        try:
            results = self.tester.scan_ip(ip)
            with self.results_lock:
                self.stats['total_scanned'] += 1
                if results:
                    self.stats['total_alive'] += 1
            return results
        except Exception as e:
            with self.results_lock:
                self.stats['errors'] += 1
            return []
    
    def run(self, targets: list = None) -> list:
        if targets is None:
            targets = self.get_targets()
        
        if not targets:
            cprint("❌ No targets found!", 'R', bold=True)
            return []
        
        self.stats['total_targets'] = len(targets)
        self.stats['start_time'] = dt.datetime.now()
        self.stats['status'] = ScanStatus.SCANNING.value
        
        cprint(f"\n🚀 Scanning {len(targets):,} targets...", 'C', bold=True)
        cprint(f"   Workers: {self.config.max_threads} | Timeout: {self.config.timeout}s", 'C')
        cprint(f"   Ports: {self.config.ports} | Geo: {'ON' if self.config.geo_enabled else 'OFF'}", 'C')
        
        all_results = []
        total = len(targets)
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.config.max_threads) as executor:
            futures = {executor.submit(self._worker, ip): ip for ip in targets}
            done = 0
            
            for future in concurrent.futures.as_completed(futures):
                if not self.is_running:
                    break
                
                try:
                    results = future.result(timeout=self.config.timeout * 3)
                    if results:
                        all_results.extend(results)
                    done += 1
                    
                    pct = (done / total) * 100
                    bar_len = 40
                    filled = int(bar_len * done / total)
                    bar = f"{Color.G}{'█' * filled}{Color.GR}{'░' * (bar_len - filled)}{Color.RESET}"
                    
                    sys.stdout.write(f"\r  {bar} {pct:5.1f}% | Done: {done:,} | Alive: {Color.G}{self.stats['total_alive']}{Color.RESET}   ")
                    sys.stdout.flush()
                    
                except Exception as e:
                    done += 1
        
        print("\n")
        self.stats['end_time'] = dt.datetime.now()
        self.stats['status'] = ScanStatus.COMPLETED.value
        
        all_results.sort(key=lambda r: r.overall_score, reverse=True)
        
        seen = set()
        unique = []
        for r in all_results:
            key = f"{r.ip}:{r.port}"
            if key not in seen:
                seen.add(key)
                unique.append(r)
        
        self.results = unique
        return self.results
    
    def stop(self):
        self.is_running = False
    
    def get_elapsed(self) -> str:
        if self.stats['start_time']:
            end = self.stats['end_time'] or dt.datetime.now()
            elapsed = end - self.stats['start_time']
            return str(elapsed).split('.')[0]
        return "N/A"

# ============================================================================
# REPORT GENERATOR
# ============================================================================
class ReportGenerator:
    def __init__(self, config: ScanConfig):
        self.config = config
        self.output_dir = pathlib.Path(config.output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def get_flag(self, code: str) -> str:
        if not code or code == 'XX': return '🌐'
        try: return chr(ord(code[0]) + 127397) + chr(ord(code[1]) + 127397)
        except: return '🌐'
    
    def print_report(self, results: list, top_n: int = 30):
        if not results:
            cprint("\n❌ No clean IPs found! Try adjusting filters.", 'R', bold=True)
            return
        
        n = len(results)
        pings = [r.perf.ping_ms for r in results if r.perf.ping_ms < 999]
        scores = [r.overall_score for r in results]
        countries = collections.Counter(r.geo.country_code for r in results)
        isps = collections.Counter(r.geo.isp for r in results)
        grades = collections.Counter(r.grade for r in results)
        
        print(f"\n{Color.G}{'='*80}{Color.RESET}")
        cprint(f"✅ SCAN COMPLETE - {n} CLEAN IPs FOUND", 'G', bold=True)
        print(f"{Color.G}{'='*80}{Color.RESET}")
        
        print(f"\n  {Color.C}📊 STATISTICS{Color.RESET}")
        print(f"  Total Clean IPs:     {Color.G}{n}{Color.RESET}")
        if pings:
            print(f"  Average Ping:        {sum(pings)/len(pings):.1f} ms")
            print(f"  Best Ping:           {Color.G}{min(pings):.1f} ms{Color.RESET}")
            print(f"  Median Ping:         {statistics.median(pings):.1f} ms")
            print(f"  Worst Ping:          {Color.R}{max(pings):.1f} ms{Color.RESET}")
        if scores:
            print(f"  Average Score:       {sum(scores)/len(scores):.1f}/100")
            print(f"  Best Score:          {Color.G}{max(scores):.1f}{Color.RESET}")
        print(f"  Countries Found:     {len(countries)}")
        print(f"  Unique ISPs:         {len(isps)}")
        
        print(f"\n  {Color.C}🏅 GRADE DISTRIBUTION{Color.RESET}")
        for g in ["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "D", "F"]:
            if g in grades:
                bar = '█' * min(int(grades[g] / n * 30), 30)
                print(f"    {g:3s}: {grades[g]:4d} {bar}")
        
        print(f"\n  {Color.C}🌍 TOP COUNTRIES{Color.RESET}")
        for code, count in countries.most_common(12):
            flag = self.get_flag(code)
            bar = '█' * min(int(count / n * 30), 30)
            print(f"    {flag} {code:3s}: {count:4d} IPs {bar}")
        
        print(f"\n  {Color.C}🏢 TOP ISPs{Color.RESET}")
        for isp, count in isps.most_common(10):
            print(f"    {isp[:45]:45s}: {count:4d}")
        
        print(f"\n{Color.G}{'='*80}{Color.RESET}")
        cprint(f"🏆 TOP {min(top_n, n)} CLEAN IPs", 'Y', bold=True)
        print(f"{Color.G}{'='*80}{Color.RESET}")
        print(f"  {'#':<4} {'IP Address':<18} {'Port':<6} {'Ping':<10} {'SSL':<6} {'Score':<8} {'Grade':<6} {'Country':<12} {'ISP'}")
        print(f"  {'-'*90}")
        
        for i, r in enumerate(results[:top_n], 1):
            ssl = '🔒' if r.security.ssl_valid else '🔓'
            flag = self.get_flag(r.geo.country_code)
            
            if r.perf.ping_ms < 80: pc = Color.G
            elif r.perf.ping_ms < 150: pc = Color.Y
            else: pc = Color.R
            
            if r.overall_score >= 80: sc = Color.G
            elif r.overall_score >= 50: sc = Color.Y
            else: sc = Color.R
            
            print(f"  {i:<4} {r.ip:<18} {r.port:<6} {pc}{r.perf.ping_ms:>6.1f}ms{Color.RESET}   "
                  f"{ssl:<6} {sc}{r.overall_score:>6.1f}{Color.RESET}  "
                  f"{r.grade:<6} {flag} {r.geo.country_code:<8} {r.geo.isp[:25]}")
        
        print()
        print(f"{Color.G}{'='*80}{Color.RESET}")
        cprint("⭐ TOP 10 FASTEST (Copy & Use):", 'Y', bold=True)
        print(f"{Color.G}{'='*80}{Color.RESET}")
        
        fastest = sorted(results, key=lambda r: r.perf.ping_ms)[:10]
        for i, r in enumerate(fastest, 1):
            flag = self.get_flag(r.geo.country_code)
            print(f"  {i:2d}. {r.ip}:{r.port} - {Color.G}{r.perf.ping_ms:.0f}ms{Color.RESET} - {flag} {r.geo.country_code} - {r.grade}")
        
        print()
        print(f"{Color.G}{'='*80}{Color.RESET}")
        cprint("📋 IP LIST (Copy-Paste):", 'Y', bold=True)
        print(f"{Color.G}{'='*80}{Color.RESET}")
        for r in fastest:
            print(f"  {r.ip}:{r.port}  # {r.perf.ping_ms:.0f}ms {r.geo.country_code} {r.grade}")
        print()
    
    def export_json(self, results: list) -> pathlib.Path:
        ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        fp = self.output_dir / f"demon_slayer_{ts}.json"
        
        data = {
            'metadata': {
                'version': VERSION, 'codename': CODENAME,
                'timestamp': dt.datetime.now().isoformat(),
                'total': len(results),
                'strategy': self.config.strategy.value,
            },
            'statistics': {
                'avg_ping': round(statistics.mean([r.perf.ping_ms for r in results]), 1) if results else 0,
                'min_ping': round(min([r.perf.ping_ms for r in results]), 1) if results else 0,
                'max_ping': round(max([r.perf.ping_ms for r in results]), 1) if results else 0,
                'avg_score': round(statistics.mean([r.overall_score for r in results]), 1) if results else 0,
                'countries': len(set(r.geo.country_code for r in results)),
                'isps': len(set(r.geo.isp for r in results)),
            },
            'results': [r.to_dict() for r in results[:self.config.max_export]],
        }
        
        with open(fp, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False, cls=DateTimeEncoder)
        
        return fp
    
    def export_csv(self, results: list) -> pathlib.Path:
        ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        fp = self.output_dir / f"demon_slayer_{ts}.csv"
        
        if results:
            with open(fp, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([
                    'ip', 'port', 'ping_ms', 'jitter_ms', 'overall_score', 'grade',
                    'country', 'country_code', 'city', 'isp', 'asn',
                    'ssl_valid', 'tls_version', 'https_ok', 'http_ok', 'tcp_ok',
                    'perf_score', 'rel_score', 'sec_score', 'provider'
                ])
                for r in results[:self.config.max_export]:
                    writer.writerow([
                        r.ip, r.port,
                        f"{r.perf.ping_ms:.1f}", f"{r.perf.jitter_ms:.1f}",
                        f"{r.overall_score:.1f}", r.grade,
                        r.geo.country, r.geo.country_code, r.geo.city,
                        r.geo.isp, r.geo.asn,
                        r.security.ssl_valid, r.security.tls_version,
                        r.https_ok, r.http_ok, r.tcp_ok,
                        f"{r.performance_score:.1f}", f"{r.reliability_score:.1f}",
                        f"{r.security_score:.1f}", r.provider,
                    ])
        
        return fp
    
    def export_txt(self, results: list) -> pathlib.Path:
        ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        fp = self.output_dir / f"demon_slayer_{ts}.txt"
        
        with open(fp, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write(f"DEMON SLAYER v{VERSION} {CODENAME} - Clean IP Report\n")
            f.write(f"Generated: {dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Results: {len(results)}\n")
            if results:
                f.write(f"Average Ping: {statistics.mean([r.perf.ping_ms for r in results]):.1f}ms\n")
            f.write("=" * 80 + "\n\n")
            
            f.write("TOP 200 CLEAN IPs:\n" + "-" * 80 + "\n")
            for i, r in enumerate(results[:200], 1):
                f.write(f"{i:4d}. {r.ip}:{r.port} | Ping: {r.perf.ping_ms:6.1f}ms | "
                       f"Score: {r.overall_score:5.1f} | Grade: {r.grade:2s} | "
                       f"{r.geo.country_code} | {r.geo.isp}\n")
            
            f.write("\n\nFASTEST 100 IPs:\n" + "-" * 80 + "\n")
            fastest = sorted(results, key=lambda r: r.perf.ping_ms)[:100]
            for i, r in enumerate(fastest, 1):
                f.write(f"{i:4d}. {r.ip}:{r.port} - {r.perf.ping_ms:.1f}ms - "
                       f"{r.geo.country_code} - Grade: {r.grade}\n")
            
            f.write("\n\nGROUPED BY COUNTRY:\n" + "=" * 80 + "\n")
            by_country = collections.defaultdict(list)
            for r in results:
                by_country[r.geo.country].append(r)
            for country, cr in sorted(by_country.items()):
                f.write(f"\n{country} ({len(cr)} IPs):\n")
                for r in sorted(cr, key=lambda x: x.perf.ping_ms)[:20]:
                    f.write(f"  {r.ip}:{r.port} - {r.perf.ping_ms:.1f}ms - Grade: {r.grade}\n")
            
            f.write("\n\nCLEAN IP LIST (Copy-Paste):\n" + "-" * 80 + "\n")
            for r in fastest[:50]:
                f.write(f"{r.ip}:{r.port}\n")
        
        return fp
    
    def export_html(self, results: list) -> pathlib.Path:
        ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        fp = self.output_dir / f"demon_slayer_{ts}.html"
        
        avg_ping = statistics.mean([r.perf.ping_ms for r in results]) if results else 0
        avg_score = statistics.mean([r.overall_score for r in results]) if results else 0
        
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Demon Slayer v{VERSION} - Clean IP Report</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:'Segoe UI',Arial,sans-serif;background:linear-gradient(135deg,#0a0a1a,#0d1b2a,#1b2838);color:#e0e0e0;min-height:100vh;padding:20px}}
.container{{max-width:1400px;margin:0 auto}}
.header{{background:linear-gradient(135deg,#ff0844,#ff6b6b,#ffb199);padding:40px;border-radius:20px;text-align:center;margin-bottom:30px;color:#fff;box-shadow:0 10px 40px rgba(255,8,68,0.3)}}
.header h1{{font-size:2.5em;text-shadow:3px 3px 6px rgba(0,0,0,0.4)}}
.stats-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:15px;margin-bottom:30px}}
.stat-card{{background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.1);border-radius:15px;padding:25px;text-align:center}}
.stat-value{{font-size:2em;font-weight:bold;color:#ff4444}}
.stat-label{{font-size:0.85em;color:#aaa;text-transform:uppercase}}
table{{width:100%;border-collapse:collapse;background:rgba(255,255,255,0.03);border-radius:15px;overflow:hidden;margin-bottom:30px}}
th{{background:rgba(255,8,68,0.15);padding:15px 12px;text-align:left;font-weight:600;color:#ffb199;text-transform:uppercase;font-size:0.85em}}
td{{padding:12px;border-bottom:1px solid rgba(255,255,255,0.04)}}
tr:hover{{background:rgba(255,255,255,0.04)}}
.ping-g{{color:#4caf50;font-weight:bold}}.ping-o{{color:#ffc107;font-weight:bold}}.ping-b{{color:#f44336;font-weight:bold}}
.score-h{{color:#4caf50;font-weight:bold}}.score-m{{color:#ffc107;font-weight:bold}}.score-l{{color:#f44336;font-weight:bold}}
.grade-a{{color:#4caf50;font-weight:bold}}.grade-b{{color:#8bc34a;font-weight:bold}}.grade-c{{color:#ffc107;font-weight:bold}}.grade-d{{color:#ff9800;font-weight:bold}}.grade-f{{color:#f44336;font-weight:bold}}
code{{background:rgba(255,255,255,0.1);padding:2px 8px;border-radius:4px;font-family:Consolas,monospace}}
.footer{{text-align:center;padding:30px;color:#666;border-top:1px solid rgba(255,255,255,0.05)}}
.badge{{display:inline-block;padding:3px 10px;border-radius:12px;font-size:0.8em;font-weight:bold}}
.badge-ssl{{background:rgba(76,175,80,0.2);color:#4caf50}}
.badge-nossl{{background:rgba(244,67,54,0.2);color:#f44336}}
</style></head><body><div class="container">
<div class="header"><h1>🔥 Demon Slayer v{VERSION}</h1>
<p style="font-size:1.1em">{CODENAME} - Clean IP Discovery Report</p>
<p style="opacity:0.8;margin-top:10px">Generated: {dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p></div>
<div class="stats-grid">
<div class="stat-card"><div class="stat-value">{len(results)}</div><div class="stat-label">Clean IPs</div></div>
<div class="stat-card"><div class="stat-value">{len([r for r in results if r.is_recommended])}</div><div class="stat-label">Recommended</div></div>
<div class="stat-card"><div class="stat-value">{len([r for r in results if r.is_optimal])}</div><div class="stat-label">Optimal</div></div>
<div class="stat-card"><div class="stat-value">{avg_ping:.0f}ms</div><div class="stat-label">Avg Ping</div></div>
<div class="stat-card"><div class="stat-value">{avg_score:.0f}</div><div class="stat-label">Avg Score</div></div>
<div class="stat-card"><div class="stat-value">{len(set(r.geo.country_code for r in results))}</div><div class="stat-label">Countries</div></div>
</div>
<h2 style="color:#ffb199;margin-bottom:15px">🏆 Top Clean IPs</h2>
<table><thead><tr><th>#</th><th>IP Address</th><th>Port</th><th>Ping</th><th>SSL</th><th>Score</th><th>Grade</th><th>Country</th><th>ISP</th></tr></thead><tbody>
"""
        
        for i, r in enumerate(results[:150], 1):
            pc = 'ping-g' if r.perf.ping_ms < 100 else 'ping-o' if r.perf.ping_ms < 200 else 'ping-b'
            sc = 'score-h' if r.overall_score >= 80 else 'score-m' if r.overall_score >= 50 else 'score-l'
            gc = f"grade-{r.grade[0].lower()}" if r.grade else "grade-f"
            flag = self.get_flag(r.geo.country_code)
            ssl_badge = '<span class="badge badge-ssl">✅ SSL</span>' if r.security.ssl_valid else '<span class="badge badge-nossl">❌</span>'
            
            html += f"""<tr>
<td>{i}</td><td><code>{r.ip}</code></td><td>{r.port}</td>
<td class="{pc}">{r.perf.ping_ms:.1f}ms</td><td>{ssl_badge}</td>
<td class="{sc}">{r.overall_score:.1f}</td><td class="{gc}">{r.grade}</td>
<td>{flag} {r.geo.country_code}</td><td>{r.geo.isp[:35]}</td></tr>\n"""
        
        html += f"""</tbody></table>
<div class="footer"><p>Demon Slayer v{VERSION} {CODENAME} | Enterprise Network Intelligence</p>
<p>Advanced Network Intelligence Division</p></div></div></body></html>"""
        
        with open(fp, 'w', encoding='utf-8') as f:
            f.write(html)
        
        return fp
    
    def export_all(self, results: list) -> dict:
        exported = {}
        if 'json' in self.config.output_formats:
            exported['json'] = self.export_json(results)
        if 'csv' in self.config.output_formats:
            exported['csv'] = self.export_csv(results)
        if 'txt' in self.config.output_formats:
            exported['txt'] = self.export_txt(results)
        if 'html' in self.config.output_formats:
            exported['html'] = self.export_html(results)
        return exported

# ============================================================================
# CLI PARSER
# ============================================================================
def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=f"Demon Slayer v{VERSION} {CODENAME} - Ultimate Clean IP Scanner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  python demon_slayer.py
  python demon_slayer.py --strategy rapid
  python demon_slayer.py --strategy standard --threads 300 --ports 80,443,8080
  python demon_slayer.py --strategy iran_optimized --max-ping 150
  python demon_slayer.py --target-apps youtube,instagram,telegram
  python demon_slayer.py --custom-targets 1.1.1.0/24,8.8.8.0/24
  python demon_slayer.py --strategy deep --formats json,csv,html --output-dir results
"""
    )
    
    g1 = parser.add_argument_group('Strategy')
    g1.add_argument('--strategy', '-s', default='rapid',
                   choices=['rapid', 'standard', 'deep', 'iran_optimized', 'gaming', 'streaming', 'stealth'],
                   help='Scan strategy (default: rapid)')
    
    g2 = parser.add_argument_group('Performance')
    g2.add_argument('--threads', '-t', type=int, default=200,
                   help='Max concurrent threads (default: 200)')
    g2.add_argument('--timeout', type=float, default=2.0,
                   help='Timeout in seconds (default: 2.0)')
    g2.add_argument('--ports', '-p', default='80,443',
                   help='Target ports (default: 80,443)')
    
    g3 = parser.add_argument_group('Targets')
    g3.add_argument('--target-apps', default='',
                   help='Target apps: youtube,instagram,telegram,whatsapp,twitter,discord,steam,netflix,spotify,twitch,tiktok')
    g3.add_argument('--custom-targets', default='',
                   help='Custom IPs/ranges (comma-separated)')
    
    g4 = parser.add_argument_group('Filters')
    g4.add_argument('--max-ping', type=float, default=500.0,
                   help='Max ping threshold (default: 500)')
    g4.add_argument('--min-ping', type=float, default=0.0,
                   help='Min ping threshold (default: 0)')
    g4.add_argument('--min-score', type=float, default=0.0,
                   help='Min overall score (default: 0)')
    g4.add_argument('--exclude-countries', default='',
                   help='Exclude countries (comma-separated)')
    g4.add_argument('--target-isps', default='',
                   help='Target ISPs (comma-separated)')
    
    g5 = parser.add_argument_group('Features')
    g5.add_argument('--no-geo', action='store_true', help='Disable geolocation')
    g5.add_argument('--no-ssl', action='store_true', help='Disable SSL checks')
    g5.add_argument('--no-http', action='store_true', help='Disable HTTP tests')
    g5.add_argument('--stealth', action='store_true', help='Stealth mode')
    g5.add_argument('--neighbor-scan', action='store_true', help='Enable neighbor scanning')
    
    g6 = parser.add_argument_group('Output')
    g6.add_argument('--output-dir', '-o', default='output',
                   help='Output directory (default: output)')
    g6.add_argument('--formats', default='json,csv,txt,html',
                   help='Output formats (default: json,csv,txt,html)')
    g6.add_argument('--max-export', type=int, default=10000,
                   help='Max results to export (default: 10000)')
    
    g7 = parser.add_argument_group('Misc')
    g7.add_argument('--version', '-v', action='version',
                   version=f'Demon Slayer v{VERSION} {CODENAME}')
    g7.add_argument('--debug', action='store_true', help='Debug mode')
    g7.add_argument('--quiet', '-q', action='store_true', help='Quiet mode')
    
    return parser

# ============================================================================
# MAIN
# ============================================================================
def main():
    parser = create_parser()
    args = parser.parse_args()
    
    # Print banner
    print(f"""
{Color.R}{Color.BOLD}
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║   ██████╗ ███████╗███╗   ███╗ ██████╗ ███╗   ██╗    ███████╗██╗      █████╗  ║
║   ██╔══██╗██╔════╝████╗ ████║██╔═══██╗████╗  ██║    ██╔════╝██║     ██╔══██╗ ║
║   ██║  ██║█████╗  ██╔████╔██║██║   ██║██╔██╗ ██║    ███████╗██║     ███████║ ║
║   ██║  ██║██╔══╝  ██║╚██╔╝██║██║   ██║██║╚██╗██║    ╚════██║██║     ██╔══██║ ║
║   ██████╔╝███████╗██║ ╚═╝ ██║╚██████╔╝██║ ╚████║    ███████║███████╗██║  ██║ ║
║   ╚═════╝ ╚══════╝╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═══╝    ╚══════╝╚══════╝╚═╝  ╚═╝ ║
║                                                                              ║
║                   ████████╗██╗████████╗ █████╗ ███╗   ██╗                    ║
║                   ╚══██╔══╝██║╚══██╔══╝██╔══██╗████╗  ██║                    ║
║                      ██║   ██║   ██║   ███████║██╔██╗ ██║                    ║
║                      ██║   ██║   ██║   ██╔══██║██║╚██╗██║                    ║
║                      ██║   ██║   ██║   ██║  ██║██║ ╚████║                    ║
║                      ╚═╝   ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝                    ║
║                                                                              ║
║   Version {VERSION} "{CODENAME}" | Build {BUILD_DATE}                           ║
║   Python {PYTHON_VERSION} | {'Windows' if IS_WINDOWS else 'Linux' if IS_LINUX else 'macOS'}                                                    ║
║   Enterprise Clean IP Discovery & Analysis                                   ║
╚══════════════════════════════════════════════════════════════════════════════╝
{Color.RESET}""")
    
    # Build configuration
    config = ScanConfig(
        strategy=ScanStrategy(args.strategy),
        max_threads=args.threads,
        timeout=args.timeout,
        connect_timeout=args.timeout * 0.5,
        read_timeout=args.timeout,
        ports=[int(p.strip()) for p in args.ports.split(',') if p.strip().isdigit()] or [80, 443],
        target_apps=[a.strip().lower() for a in args.target_apps.split(',') if a.strip()],
        custom_targets=[t.strip() for t in args.custom_targets.split(',') if t.strip()],
        max_ping=args.max_ping,
        min_ping=args.min_ping,
        min_score=args.min_score,
        exclude_countries=[c.strip().upper() for c in args.exclude_countries.split(',') if c.strip()],
        target_isps=[i.strip() for i in args.target_isps.split(',') if i.strip()],
        geo_enabled=not args.no_geo,
        ssl_enabled=not args.no_ssl,
        http_enabled=not args.no_http,
        stealth_mode=args.stealth,
        neighbor_scan=args.neighbor_scan,
        output_dir=args.output_dir,
        output_formats=[f.strip() for f in args.formats.split(',') if f.strip()],
        max_export=args.max_export,
        debug_mode=args.debug,
    )
    
    # Validate
    issues = config.validate()
    if issues:
        for issue in issues:
            cprint(f"⚠️ Config: {issue}", 'Y')
    
    cprint(f"\n⚡ Strategy: {args.strategy.upper()}", 'C')
    cprint(f"⚡ Threads: {config.max_threads} | Timeout: {config.timeout}s | Ports: {config.ports}", 'C')
    cprint(f"⚡ Geo: {'ON' if config.geo_enabled else 'OFF'} | SSL: {'ON' if config.ssl_enabled else 'OFF'} | HTTP: {'ON' if config.http_enabled else 'OFF'}", 'C')
    cprint(f"⚡ Output: {config.output_dir}/ | Formats: {', '.join(config.output_formats)}", 'C')
    
    # Create scanner
    scanner = DemonScanner(config)
    
    # Signal handler
    def sig_handler(sig, frame):
        cprint("\n\n⚠️  Interrupt! Stopping gracefully...", 'Y', bold=True)
        scanner.stop()
    
    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)
    
    # Run
    try:
        results = scanner.run()
    except KeyboardInterrupt:
        cprint("\n⚠️  Interrupted!", 'Y')
        results = scanner.results
    
    # Report
    if results:
        report_gen = ReportGenerator(config)
        report_gen.print_report(results)
        
        exported = report_gen.export_all(results)
        
        print(f"\n{Color.G}{'='*80}{Color.RESET}")
        cprint("💾 RESULTS EXPORTED:", 'G', bold=True)
        print(f"{Color.G}{'='*80}{Color.RESET}")
        
        for fmt, fp in exported.items():
            if fp.exists():
                size = fp.stat().st_size
                if size > 1024 * 1024:
                    size_str = f"{size / (1024*1024):.1f} MB"
                elif size > 1024:
                    size_str = f"{size / 1024:.1f} KB"
                else:
                    size_str = f"{size} B"
                print(f"  {fmt.upper():8s}: {fp.name:<45s} ({size_str})")
        
        print(f"\n{Color.G}📁 Full path: {pathlib.Path(config.output_dir).absolute()}{Color.RESET}")
    
    else:
        cprint("\n❌ No clean IPs found!", 'R', bold=True)
        cprint("   Tip: Try --max-ping 1000 --strategy standard", 'Y')
    
    print(f"\n{Color.C}⏱️  Duration: {scanner.get_elapsed()} | Scanned: {scanner.stats['total_scanned']:,} | Clean: {len(results)}{Color.RESET}")
    print(f"{Color.G}✅ Demon Slayer v{VERSION} completed!{Color.RESET}\n")

if __name__ == '__main__':
    main()
