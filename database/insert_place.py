
from database.connection import get_connection


def insert_place():
    conn = get_connection()

    try:
        cursor = conn.cursor()

        query = """
            INSERT INTO places (
                name,
                category,
                address,
                latitude,
                longitude,
                description,
                source,
                source_id
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (source, source_id)
            DO NOTHING;
        """

        place = (
            "전주경기전",
            "관광지",
            "전북특별자치도 전주시 완산구 태조로 44",
            35.8154,
            127.1492,
            "조선 태조 이성계의 어진을 봉안한 역사 유적",
            "manual",
            "test_002"
        )

        cursor.execute(query, place)
        conn.commit()

        print("장소 데이터 저장 완료!")

    except Exception as e:
        conn.rollback()
        print("데이터 저장 실패:", e)

    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    insert_place()
