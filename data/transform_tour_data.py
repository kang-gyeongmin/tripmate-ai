
import json
from pathlib import Path

# 프로젝트 경로
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"


def transform_tour_data():
    # 가장 최근에 수집한 원본 JSON 파일 찾기
    raw_files = sorted(
        RAW_DIR.glob("jeonju_places_*.json"),
        key=lambda path: path.stat().st_mtime,
        reverse=True
    )

    if not raw_files:
        raise FileNotFoundError("원본 JSON 파일이 없습니다.")

    raw_file = raw_files[0]

    with open(raw_file, "r", encoding="utf-8") as file:
        raw_data = json.load(file)

    items = (
        raw_data["response"]["body"]
        ["items"]["item"]
    )

    if isinstance(items, dict):
        items = [items]

    transformed_data = []

    for item in items:
        place = {
            "name": item.get("title"),
            "category": "관광지",
            "address": item.get("addr1"),
            "latitude": float(item["mapy"]) if item.get("mapy") else None,
            "longitude": float(item["mapx"]) if item.get("mapx") else None,
            "description": None,
            "source": "tour_api",
            "source_id": item.get("contentid")
        }

        # 필수 데이터 검증
        if not place["name"] or not place["source_id"]:
            continue

        transformed_data.append(place)

    # 가공 데이터 저장
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    output_file = PROCESSED_DIR / "jeonju_places_cleaned.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            transformed_data,
            file,
            ensure_ascii=False,
            indent=2
        )

    print(f"원본 데이터: {len(items)}건")
    print(f"가공 데이터: {len(transformed_data)}건")
    print(f"저장 위치: {output_file}")


if __name__ == "__main__":
    transform_tour_data()
