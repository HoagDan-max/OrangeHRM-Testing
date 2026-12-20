"""Đọc test data từ file JSON trong thư mục testdata/.

Trong JSON có thể dùng token {rand} (6 chữ cái ngẫu nhiên) để mỗi lần chạy tạo
dữ liệu không trùng, ví dụ:  "first_name": "Auto{rand}"
"""
import json
import os
import random
import string

DATA_DIR = os.path.dirname(os.path.abspath(__file__))


def _replace(obj, rand):
    if isinstance(obj, str):
        return obj.replace("{rand}", rand)
    if isinstance(obj, list):
        return [_replace(i, rand) for i in obj]
    if isinstance(obj, dict):
        return {k: _replace(v, rand) for k, v in obj.items()}
    return obj


def load(name):
    """load('recruitment_data') -> dict. Mỗi lần gọi sinh {rand} mới."""
    with open(os.path.join(DATA_DIR, f"{name}.json"), encoding="utf-8") as f:
        data = json.load(f)
    rand = "".join(random.choices(string.ascii_lowercase, k=6))
    return _replace(data, rand)
