#!/usr/bin/env python3
"""Run Walmart notifier Tool"""
from src.app import run

if __name__ == "__main__":
    import asyncio
    asyncio.run(run())
