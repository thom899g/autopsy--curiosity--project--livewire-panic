"""
ADVERSARIAL AUTOPSY: Project Livewire Panic
Fixed Implementation with Robust Error Handling and State Management

Mission Objective: Analyze failure of DeepSeek model coordination and implement resilient solution
Failure Mode: Model API timeout/coordination failure
"""

import os
import sys
import json
import time
import logging
import asyncio
import traceback
from typing import Optional, Dict, Any, List, Tuple
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
from enum import Enum
from pathlib import Path

# Standard libraries only - no hallucinations
import requests
from requests.exceptions import (
    RequestException, 
    Timeout, 
    ConnectionError, 
    HTTPError
)

# Firebase for state management (CRITICAL as per requirements)
try:
    import firebase_admin
    from firebase_admin import credentials, firestore, initialize_app
    FIREBASE_AVAILABLE = True
except ImportError as e:
    logging.warning(f"Firebase not available: {e}")
    FIREBASE_AVAILABLE = False

# Configure logging FIRST (before any operations)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(