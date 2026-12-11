import os
import json
from datetime import datetime
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("TOUR_API_KEY")

BASE_URL = (
    "https://apis.data.go.kr/B551011/"
    "KorService2/areaBasedList2"
)

def collect_jeonju_places():
    if not API_KEY:
        raise ValueError(".env 파일에서 TOUR_API_KEY를 찾을 수 없습니다.")
    
    params = {
        "serviceKey": API_KEY,
        "MobileOS": "ETC",
        "MobileApp": "TripMateAI",
        "_type": "json",
        "numOfRows": 100,
        "pageNo": 1,
        "areaCode": 37,
        "sigunguCode": 12,
        "contentTypeId": 12,
    }
    
    response = requests.get(
        BASE_URL,
        params=params,
        timeout=30
    )
    
    response.raise_for_status()
    
    data = response.json()
    
    header = data.get("response", {}).get("header", {})
    result_code = header.get("resultCode")
    
    if result_code != "0000":
        raise RuntimeError(
            f"API 오류: {header.get('resultMsg')}"
        )
    
    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    filename = (
        f"jeonju_places_"
        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    )
    output_path = output_dir / filename
    
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False,indent=2)
        
    items = (
        data.get("response", {})
        .get("body", {})
        .get("items", {})
        .get("item", [])
    )
    
    if isinstance(items, dict):
        items = [items]
    
    print(f"수집 완료: {len(items)}건")
    print(f"원본 파일 저장: {output_path}")
    
    for place in items[:5]:
        print(
            place.get("title"),
            place.get("addr1")
        )
        
if __name__ == "__main__":
    collect_jeonju_places()