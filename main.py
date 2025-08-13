import streamlit as st

# 데이터 샘플 (실제로는 DB나 외부 파일로 관리 가능)
food_dict = {
    "서울": ["평양냉면", "곱창구이", "마포 갈비"],
    "부산": ["돼지국밥", "밀면", "회백반"],
    "전주": ["비빔밥", "콩나물국밥", "전주한정식"],
    "대구": ["막창", "따로국밥", "찜갈비"],
    "광주": ["한우육회", "떡갈비", "광주상추튀김"],
    "강릉": ["물회", "회덮밥", "초당두부"]
}

# 앱 제목과 설명
st.set_page_config(page_title="지역별 맛집 음식 추천", layout="centered")
st.title("🍽️ 지역별 맛있는 음식 추천기")
st.markdown("""
### 전국 방방곡곡, 그 지역에 가면 꼭 먹어야 할 음식!
지역을 선택하면 대표 음식들을 추천해드릴게요 🍜🍖🍱
""")

# 지역 선택 드롭다운
region = st.selectbox("지역을 선택하세요:", list(food_dict.keys()), index=0)

# 음식 추천 결과
if region:
    st.subheader(f"📍 {region}에서 먹어봐야 할 음식")
    for food in food_dict[region]:
        st.markdown(f"- {food}")

# 추가 기능 제안
st.markdown("""
---
✅ 더 많은 음식 데이터를 원하시면 데이터 파일과 연결하거나 사용자 리뷰 기능을 추가할 수 있어요.
📷 음식 사진도 함께 보여주고 싶다면 이미지 업로드 기능도 넣어볼 수 있어요!
""")
