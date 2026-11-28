"""나에게 맞는 취미 찾기 | 설치: python -m pip install streamlit
실행: python -m streamlit run app.py
"""
from html import escape
from typing import NamedTuple

import streamlit as st


# Q5·Q6은 5점 중요도 라디오, 나머지는 두 선택지 사이의 슬라이더다.
class Question(NamedTuple):
    title: str
    left: str
    right: str


QUESTIONS = [
    Question("📍 평소 취미 시간을 어디에서 보내고 싶나요?", "🏠 편안한 실내", "🌳 탁 트인 야외"),
    Question("👥 취미를 즐길 때 어느 쪽이 더 좋은가요?", "🎧 혼자 내 속도로", "👥 함께 즐기기"),
    Question("⚡ 어떤 활동을 하면 기분 전환이 잘 되나요?", "📖 앉아서 집중하기", "🏃 몸을 움직이기"),
    Question("🧭 취미를 할 때 어떤 방식이 편한가요?", "📋 순서대로 하기", "🎨 자유롭게 바꾸기"),
    Question("💰 취미를 고를 때, 시작 비용이 적게 드는 게 얼마나 중요한가요?", "전혀 중요하지 않아요", "매우 중요해요"),
    Question("⏱️ 짧은 시간만 내도 즐길 수 있다는 점이 얼마나 중요한가요?", "전혀 중요하지 않아요", "매우 중요해요"),
    Question("📚 토요일 오후, 같은 책을 읽는다면 어디에 자리를 잡을까요?", "☕ 아늑한 북카페", "🌳 공원 벤치"),
    Question("🎟️ 해보고 싶던 취미 체험을 발견했어요. 어떻게 신청할까요?", "🙋 혼자 신청", "👥 친구와 신청"),
    Question("🌿 오랜만에 공원에 왔어요. 어느 쪽이 끌리나요?", "🎨 풍경 그리기", "🚶 산책로 걷기"),
    Question("🏺 도예 체험에서 머그잔을 만들어요. 어떻게 시작할까요?", "📋 예시 따라 만들기", "🏺 자유롭게 만들기"),
]


class Axis(NamedTuple):
    name: str
    left: str
    right: str
    english: tuple[str, str]
    preference: int
    situation: int


AXES = [
    Axis("장소", "실내", "야외", ("Indoor", "Outdoor"), 1, 7),
    Axis("동행", "혼자", "함께", ("Solo", "Together"), 2, 8),
    Axis("활동량", "차분함", "활동적", ("Calm", "Active"), 3, 9),
    Axis("진행 방식", "정해진 방식", "자유로운 방식", ("Guided", "Free"), 4, 10),
]


# 유형별 이름, 소개, 추천 취미, 비용·시간을 고려한 첫 활동을 한곳에서 편집한다.
class Hobby(NamedTuple):
    icon: str
    name: str
    start: str


class Profile(NamedTuple):
    emoji: str
    name: str
    description: str
    hobbies: tuple[Hobby, Hobby, Hobby]
    budget_tip: str
    short_tip: str


PROFILES = {
    "ISAG": Profile("🧘", "루틴 수련가", "내 속도로 연습한 동작이 어제보다 자연스러워지는 순간을 즐겨요.",
                    (
                        Hobby("🧘", "영상 필라테스", "매트 위에서 초급 영상의 첫 동작을 따라 해보세요."),
                        Hobby("🎵", "K팝 안무 연습", "좋아하는 곡의 후렴 여덟 박자만 익혀보세요."),
                        Hobby("🧗", "실내 클라이밍", "실내 암장에서 초보자용 코스 하나를 골라보세요."),
                    ), "무료 안무 영상으로 좋아하는 곡의 후렴을 골라보세요.", "필라테스 동작 하나를 골라 10분만 연습해 보세요."),
    "ISAF": Profile("🏋️", "마이페이스 운동가", "운동량과 속도를 그날의 컨디션에 맞춰 정할 때 즐거워요.",
                    (
                        Hobby("🏋️", "헬스장 자유 운동", "첫날은 기구 한 가지의 사용법부터 익혀보세요."),
                        Hobby("🏊", "실내 자유수영", "자유수영 시간에 편한 영법으로 한 레인을 왕복해 보세요."),
                        Hobby("🚲", "실내 자전거", "좋아하는 노래 두 곡 동안 편한 속도로 페달을 밟아보세요."),
                    ), "장기 등록 전 가까운 공공 체육시설의 일일 이용료를 확인해 보세요.", "실내 자전거나 가까운 운동 기구 하나로 15분만 움직여 보세요."),
    "ISCG": Profile("🧶", "차근차근 장인", "순서대로 손을 움직여 내 앞에 완성품이 놓이는 과정을 즐겨요.",
                    (
                        Hobby("🍪", "홈베이킹", "재료가 적은 쿠키 레시피를 골라 한 판만 구워보세요."),
                        Hobby("🧶", "도안 뜨개질", "작은 컵받침 도안으로 첫 코를 떠보세요."),
                        Hobby("🧱", "레고 조립", "작은 모형 하나를 골라 설명서 첫 장부터 조립해 보세요."),
                    ), "집에 있는 조립 블록과 설명서로 작은 모형을 다시 만들어 보세요.", "작은 뜨개 도안을 골라 오늘은 첫 두 줄만 떠 보세요."),
    "ISCF": Profile("🎨", "방구석 창작자", "혼자 있는 조용한 시간에 빈 페이지를 내 취향으로 채우는 편이에요.",
                    (
                        Hobby("📔", "다이어리 꾸미기", "오늘 찍은 사진 한 장과 기억하고 싶은 한마디로 한 페이지를 채워보세요."),
                        Hobby("🎨", "디지털 드로잉", "그림 앱에서 책상 위 물건 하나를 두 가지 색으로 그려보세요."),
                        Hobby("✏️", "에세이 쓰기", "오늘 마음에 남은 장면을 골라 그 순간을 세 문장으로 써보세요."),
                    ), "휴대폰 메모장에 오늘 기억하고 싶은 장면 한 가지를 적어보세요.", "10분 동안 오늘의 일상을 세 문장으로 써 보세요."),
    "ITAG": Profile("🏸", "코트의 승부사", "친구와 공을 주고받고 서로의 차례를 응원할 때 힘이 나요.",
                    (
                        Hobby("🏸", "배드민턴 복식", "친구들과 서브 순서를 정하고 가벼운 복식 경기를 해보세요."),
                        Hobby("🏓", "탁구", "점수를 세기 전에 서로 공을 열 번 이어 받아보세요."),
                        Hobby("🎳", "볼링", "손에 맞는 공을 골라 친구와 첫 프레임을 시작해 보세요."),
                    ), "학교 체육관에서 라켓 대여가 가능한지 확인해 보세요.", "친구와 탁구 한 게임이나 15분 랠리를 즐겨보세요."),
    "ITAF": Profile("🛼", "자유로운 플레이메이트", "친구와 함께 움직이면서 그날의 분위기에 맞춰 활동을 바꾸는 걸 좋아해요.",
                    (
                        Hobby("🛼", "실내 롤러스케이트", "친구와 롤러장에서 편한 속도로 한 바퀴 돌아보세요."),
                        Hobby("🏊", "친구와 자유수영", "친구와 같은 시간대에 자유수영을 예약해 보세요."),
                        Hobby("🎵", "함께 춤추기", "둘 다 좋아하는 노래를 틀고 후렴에 맞춰 움직여보세요."),
                    ), "집에서 친구와 플레이리스트 한 곡에 맞춰 춤춰 보세요.", "친구와 노래 두 곡을 고르고 곡이 끝날 때까지만 춤춰 보세요."),
    "ITCG": Profile("♟️", "테이블 전략가", "같은 규칙이나 단서를 두고 서로 아이디어를 주고받을 때 더 몰입해요.",
                    (
                        Hobby("🎲", "보드게임 모임", "설명이 짧은 게임 하나를 골라 연습 라운드를 해보세요."),
                        Hobby("🔎", "방탈출 카페", "친구와 초보자용 테마를 골라 첫 단서를 함께 찾아보세요."),
                        Hobby("♟️", "체스", "친구와 한 판 두고 가장 고민됐던 수를 이야기해 보세요."),
                    ), "갖고 있는 보드게임이나 무료 체스 앱으로 친구와 한 판 해보세요.", "시간을 10분씩 정해서 친구와 체스를 한 판 둬 보세요."),
    "ITCF": Profile("🎬", "취향 수집가", "같은 작품이나 재료를 두고 친구와 서로 다른 감상을 나누는 시간이 즐거워요.",
                    (
                        Hobby("🎬", "영화 감상 모임", "같은 단편영화를 본 뒤 기억에 남은 장면을 하나씩 골라보세요."),
                        Hobby("🏺", "자유 도예", "공방에서 손에 쥐기 편한 작은 컵을 만들어 보세요."),
                        Hobby("📒", "친구와 다이어리 꾸미기", "스티커나 색연필을 서로 빌려주며 같은 날을 각자 꾸며보세요."),
                    ), "이미 본 영화 한 편을 골라 친구와 마음에 든 장면을 나눠 보세요.", "짧은 영화 한 편을 보고 가장 기억나는 장면을 이야기해 보세요."),
    "OSAG": Profile("🏔️", "코스 완주자", "내가 정한 거리나 목적지에 내 힘으로 도착할 때 뿌듯해요.",
                    (
                        Hobby("👟", "러닝", "익숙한 길에 반환점을 하나 정하고 가볍게 달려보세요."),
                        Hobby("🥾", "등산 코스 완주", "가까운 산의 짧은 코스를 정해 종점까지 걸어보세요."),
                        Hobby("🚲", "자전거길 라이딩", "동네 자전거길 지도에서 첫 구간을 하나 골라보세요."),
                    ), "평소 신는 운동화로 집 근처 무료 산책로부터 시작해 보세요.", "왕복 15분짜리 코스를 정해 가볍게 달려보세요."),
    "OSAF": Profile("🧭", "골목 탐험가", "혼자 길을 걷다 처음 보는 골목을 만나면 슬쩍 방향을 틀어보고 싶어져요.",
                    (
                        Hobby("📷", "골목 사진 산책", "‘동네 간판’을 주제로 골목에서 사진 세 장을 찍어보세요."),
                        Hobby("🚲", "자유 코스 자전거 타기", "돌아올 시각만 정하고 마음에 드는 강변길을 달려보세요."),
                        Hobby("🧺", "동네 시장 탐방", "시장 골목을 한 바퀴 돌며 다시 가보고 싶은 가게를 찾아보세요."),
                    ), "휴대폰 카메라로 동네에서 마음에 든 간판을 찍어보세요.", "집 근처를 15분 걷고 풍경 사진 한 장을 남겨보세요."),
    "OSCG": Profile("🌱", "계절 기록가", "같은 곳을 꾸준히 살피며 새잎이나 계절별 별자리처럼 작은 변화를 발견하는 걸 즐겨요.",
                    (
                        Hobby("🌱", "텃밭 가꾸기", "작은 화분에 상추를 심고 첫 잎이 나온 날을 기록해 보세요."),
                        Hobby("🔭", "별자리 관측", "별자리 지도에서 오늘 찾아볼 별자리 하나를 골라보세요."),
                        Hobby("🐦", "조류 관찰", "공원 벤치에서 보이는 새 한 마리의 색과 울음소리를 기록해 보세요."),
                    ), "동네 공원에서 새를 한 마리 관찰하고 도서관 도감에서 찾아보세요.", "10분 동안 같은 자리에서 보이는 새의 색과 특징을 기록해 보세요."),
    "OSCF": Profile("📷", "풍경 수집가", "좋은 풍경을 만나면 한곳에 머물러 읽고, 그리고, 찍는 여유를 즐겨요.",
                    (
                        Hobby("📖", "공원 독서", "읽던 책을 챙겨 그늘진 벤치에서 한 장을 펼쳐보세요."),
                        Hobby("🎨", "야외 스케치", "풍경 전체에서 마음에 드는 나무 하나만 골라 그려보세요."),
                        Hobby("📷", "풍경 사진", "같은 풍경을 가까이서 한 번, 멀리서 한 번 찍어보세요."),
                    ), "읽던 책이나 종이와 연필을 들고 가까운 벤치로 가보세요.", "15분 동안 눈앞의 풍경에서 눈에 띄는 것 하나를 그려보세요."),
    "OTAG": Profile("⚽", "필드 플레이어", "잘 맞은 패스 하나, 함께 따낸 한 점에서 에너지를 얻어요.",
                    (
                        Hobby("⚽", "풋살", "친구들과 짧은 패스를 주고받으며 몸을 풀어보세요."),
                        Hobby("🏀", "야외 농구", "가까운 코트에서 다섯 골을 먼저 넣는 경기를 해보세요."),
                        Hobby("🎾", "테니스 복식", "파트너와 자리를 정하고 서비스 한 게임을 해보세요."),
                    ), "친구가 가진 공으로 무료 개방 코트에서 농구를 시작해 보세요.", "친구들과 야외 코트에서 먼저 다섯 골을 넣는 짧은 경기를 해보세요."),
    "OTAF": Profile("🚲", "주말 원정대", "친구의 ‘저쪽도 가볼까?’ 한마디가 반가워요. 걸으며 다음 목적지를 고르는 편이에요.",
                    (
                        Hobby("🗺️", "당일치기 도보 여행", "친구와 가보고 싶던 동네에서 만나 첫 골목을 함께 골라보세요."),
                        Hobby("🚲", "강변 자전거 나들이", "강변에서 자전거를 빌려 쉬고 싶은 곳에 잠시 멈춰보세요."),
                        Hobby("🍡", "전통시장 탐방", "친구와 각자 궁금한 간식 하나씩 골라 나눠 먹어보세요."),
                    ), "교통비가 들지 않는 동네 시장을 친구와 걸어보세요.", "친구와 20분만 정해 두고 안 가본 길로 걸어보세요."),
    "OTCG": Profile("⚾", "현장 관람가", "경기 흐름을 읽고 옆 사람과 결정적인 순간을 함께 즐기는 취미가 잘 맞아요.",
                    (
                        Hobby("⚾", "야구장 직관", "응원할 선수를 한 명 골라 타석에 설 때 함께 지켜보세요."),
                        Hobby("⚽", "축구장 직관", "공을 가진 선수와 패스를 받으려는 선수의 움직임을 번갈아 보세요."),
                        Hobby("♟️", "야외 체스 모임", "휴대용 체스판을 챙겨 공원 테이블에서 한 판 둬보세요."),
                    ), "학교 운동장에서 무료로 관람할 수 있는 경기를 찾아보세요.", "가까운 운동장에서 친구와 15분 동안 한 선수의 움직임을 따라가 보세요."),
    "OTCF": Profile("🧺", "피크닉 메이트", "좋은 사람과 앉기 좋은 자리만 있으면 오후가 금방 지나가요.",
                    (
                        Hobby("🧺", "공원 피크닉", "각자 간식 한 가지를 가져와 그늘진 자리에 돗자리를 펴보세요."),
                        Hobby("🎸", "야외 버스킹 관람", "산책하다 들리는 버스킹에 잠시 멈춰 한 곡을 함께 들어보세요."),
                        Hobby("📚", "돗자리 독서 모임", "책 한 권씩 들고 만나 마음에 드는 구절을 서로 읽어주세요."),
                    ), "집에서 간식과 물을 챙겨 가까운 공원에서 만나보세요.", "20분만 돗자리를 펴고 각자 가져온 책의 한 문장을 나눠 보세요."),
}


IMPORTANCE = ("전혀 중요하지 않음", "별로 중요하지 않음", "보통", "중요함", "매우 중요함")


def analyze(answers):
    """축별 합계는 2~9의 정수. 중앙인 5.5점이 나올 수 없어 동점이 없다."""
    letters = []
    gauges = []
    for axis in AXES:
        total = answers[axis.preference] + answers[axis.situation]
        word = axis.english[0] if total <= 5 else axis.english[1]
        letters.append(word[0])
        right_percent = round((total - 2) / 7 * 100)
        gauges.append((axis, right_percent))
    return "".join(letters), gauges


# 레이아웃과 입력은 기본 위젯을 사용하고 카드의 색상과 게이지만 CSS로 꾸민다.
STYLE = """
<style>
.stApp {background: linear-gradient(155deg,#ddebff 0%,#f3f8ff 55%,#e9f2ff 100%); color:#192e51;}
[data-testid="stMainBlockContainer"] {max-width:48rem; padding-top:3.3rem;}
.st-key-question_card, .st-key-result_card, .st-key-recommend_card, .st-key-graph_card {
    background:#fff; color:#192e51; padding:clamp(1rem,4vw,2rem);
    border:1px solid #c3d8fc; border-radius:20px; box-shadow:0 8px 26px #194f7310;
}
.stApp h1, .stApp h2, .stApp h3 {color:#132c54;}
.st-key-question_card p, .st-key-result_card p, .st-key-graph_card p {color:#334967;}
.stApp button[kind="primary"] {background:#245dc0; color:white; border-color:#245dc0;}
.stApp button[kind="primary"] p {color:white;}
.stApp button[kind="secondary"] {background:white; color:#213e69; border-color:#afcaf0;}
.stApp [data-testid="stProgress"] [role="progressbar"] > div {background:#3879e2;}
/* 기본 라디오의 키보드 조작을 살리고 숫자 자체를 누를 수 있는 원으로 표시한다. */
.scale-ends {display:flex; justify-content:space-between; gap:1rem; align-items:flex-end;
    font-weight:650; color:#223e70; font-size:1rem; line-height:1.45;}
.scale-ends > span {max-width:48%; word-break:keep-all;}
.scale-ends > span:last-child {text-align:right;}
/* 다섯 칸의 너비를 같게 해 세 번째 원과 카드의 중심선을 맞춘다. */
.stApp h1, .st-key-question_card h3, .st-key-result_card h2,
.st-key-question_card [data-testid="stCaptionContainer"],
.stApp [data-testid="stProgress"] p {text-align:center; width:100%; text-wrap:balance;}
.stApp [data-testid="stHeadingWithActionElements"] {width:100%;}
.st-key-question_card [role="radiogroup"] {
    display:grid; grid-template-columns:repeat(5,minmax(0,1fr)); align-items:start; width:100%;
    gap:0; margin:.25rem auto .75rem; counter-reset:score;
}
.st-key-question_card [role="radiogroup"] label {
    counter-increment:score; display:flex; flex-direction:column; align-items:center;
    justify-content:flex-start; margin:0; padding:3px 1px; min-width:0; width:100%;
    gap:.45rem; text-align:center; cursor:pointer; box-sizing:border-box;
}
.st-key-question_card [role="radiogroup"] label::before {
    content:counter(score); display:grid; place-items:center; box-sizing:border-box;
    width:clamp(34px,9vw,44px); aspect-ratio:1; border-radius:50%;
    border:2px solid #93b5ec; background:white; color:#23467a; font-weight:650;
}
.st-key-question_card [role="radiogroup"] label:has(input:checked)::before {
    background:#245dc0; color:white; border-color:#1a499c;
}
.st-key-question_card [role="radiogroup"] label:focus-within::before {
    outline:2px solid #467ad3; outline-offset:2px;
}
.st-key-question_card [role="radiogroup"] label div:has(+ [data-testid="stMarkdownContainer"]) {
    display:none;
}
.st-key-question_card [role="radiogroup"] label > div:has([data-testid="stMarkdownContainer"]),
.st-key-question_card [role="radiogroup"] label [data-testid="stMarkdownContainer"] {
    padding:0; margin:0; max-width:100%; display:block;
}
.st-key-question_card [role="radiogroup"] label p {
    font-size:clamp(.75rem,2vw,.9rem); line-height:1.45;
    word-break:keep-all; overflow-wrap:anywhere; text-align:center; text-wrap:balance;
}
@media(max-width:640px) {
    [data-testid="stMainBlockContainer"] {padding-inline:.85rem;}
    .st-key-question_card [data-testid="stHorizontalBlock"] {
        display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:.5rem;
    }
    .st-key-question_card [data-testid="stColumn"] {min-width:0; width:100%;}
}
.gauge {margin:.55rem 0 1rem;}
.gauge-labels {display:flex; justify-content:space-between; gap:1em; font-size:.94rem;}
.track {display:flex; position:relative; height:13px; margin-top:.4rem;
        border-radius:8px; overflow:hidden; background:#346bcc;}
.track:after {content:""; position:absolute; left:50%; height:100%; border-left:2px solid white;}
.track span {background:#accfff;}
.st-key-question_card [data-testid="stSlider"] [data-orientation="horizontal"] > div:first-child:not([data-rac]) {
    background:#b6d4ff;
}
.st-key-question_card [data-rac]:has(> div > input[type="range"]) {
    background:#275ec0;
}
.st-key-question_card [data-focus-visible]:has(input[type="range"]) {
    outline:2px solid #1f4da0; outline-offset:3px;
}
.st-key-question_card [data-testid="stSliderThumbValue"] p {color:#183e89; font-weight:750;}
.stApp h1, .st-key-question_card h3, .st-key-recommend_card h3, .st-key-graph_card h3 {
    font-weight:800; color:#132c54;
}
.question-icon {font-size:1.16em; vertical-align:-.04em; line-height:1;}
.st-key-result_card {
    background:linear-gradient(120deg,#183875,#2456aa); border-color:#284f99;
    text-align:center; color:white;
}
.st-key-result_card p, .st-key-result_card [data-testid="stCaptionContainer"] p {color:#e2edff;}
.st-key-result_card .result-name {font-size:clamp(1.6rem,5vw,2.15rem); color:white; font-weight:850;
    padding:.25rem 0; line-height:1.3; word-break:keep-all;}
.st-key-result_card .result-description {max-width:36rem; margin:0 auto; text-align:center;
    text-wrap:balance; word-break:keep-all; overflow-wrap:anywhere; line-height:1.65;}
.result-code {display:block; font-size:.58em; font-weight:700; letter-spacing:.13em;
    margin:.25rem 0 .45rem; color:#c7dfff;}
.result-emoji {display:block; font-size:1.3em; line-height:1.25;}
.st-key-recommend_card strong, .gauge > strong {font-weight:800; color:#152e59;}
.gauge-side {display:flex; flex-direction:column; gap:.1rem; min-width:0;}
.gauge-side:last-child {text-align:right;}
.gauge-side .english {font-size:.9rem; font-weight:400; color:#475b77;}
.english strong {font-weight:850; color:#243d63;}
.gauge-side.chosen .english strong {color:#174ba8;}
.gauge-side.chosen .score {color:#143f8b;}
.gauge-side .score {font-weight:400;}
.cup-icon {position:relative; display:inline-block; width:1.05em; height:.72em;
    margin-right:.32em; vertical-align:-.03em; border-radius:.11em .11em .43em .43em;
    background:#4174ae; border-top:.14em solid #714a35; box-sizing:border-box;}
.cup-icon::after {content:""; position:absolute; width:.38em; height:.38em;
    top:.02em; left:92%; border:.11em solid #4174ae; border-left:0; border-radius:0 .3em .3em 0;}
.hobby-grid {display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:.65rem;}
.hobby-choice {padding:.95rem; border:1px solid #cbdffa; border-radius:14px; background:#f3f8ff;}
.hobby-symbol {display:inline-grid; place-items:center; width:2.25rem; height:2.25rem;
    background:#deebff; border-radius:.7rem; font-size:1.35rem;}
.hobby-choice strong {display:block; margin:.4rem 0 .2rem;}
.st-key-recommend_card .hobby-choice p, .st-key-recommend_card .start-tip p {
    color:#344967; line-height:1.55; margin:0; font-size:.94rem; word-break:keep-all;}
.start-tips {display:grid; grid-template-columns:1fr 1fr; gap:.8rem;}
.start-tip {padding:.35rem .75rem; border-left:3px solid #86b4f4;}
.start-tip small {display:block; color:#425c7c; margin:.15rem 0 .35rem;}
.gauge {border:1px solid #d9e6fc; background:#f5f9ff; border-radius:14px; padding:.8rem 1rem;}
.gauge > strong {display:block; margin-bottom:.4rem;}
.track {height:.65rem;}

@media (max-width:600px) {
    .hobby-grid,.start-tips {grid-template-columns:1fr;}
    .hobby-choice {display:grid; grid-template-columns:2.25rem 1fr; gap:0 .7rem;}
    .hobby-symbol {grid-row:span 2;}
    .hobby-choice strong {margin:0 0 .2rem;}
}
</style>
"""


def with_emoji(label):
    """앞의 이모지만 확대하고 바로 뒤의 문구는 원래 크기를 유지한다."""
    emoji, text = label.split(" ", 1)
    if emoji == "☕":
        return f'<span class="cup-icon" aria-hidden="true"></span> {escape(text)}'
    return f'<span class="question-icon" aria-hidden="true">{escape(emoji)}</span> {escape(text)}'


def show_question(number):
    question = QUESTIONS[number - 1]
    answers = st.session_state.answers
    with st.container(key="question_card"):
        section = "이번 주말의 선택" if number >= 7 else ("시작 조건" if number >= 5 else "평소의 취미 선호")
        st.caption(f"질문 {number} / {len(QUESTIONS)} · {section}")
        st.markdown(f"<h3>{with_emoji(question.title)}</h3>", unsafe_allow_html=True)
        widget_key = f"response_{number}"
        saved = answers.get(number)
        if number in (5, 6):
            value = st.radio(
                question.title, [1, 2, 3, 4, 5], horizontal=True,
                format_func=lambda score: IMPORTANCE[score - 1], width="stretch",
                index=None if saved is None else saved - 1,
                key=widget_key, label_visibility="collapsed",
            )
        else:
            st.markdown(
                f'<div class="scale-ends"><span>{with_emoji(question.left)}</span>'
                f'<span>{with_emoji(question.right)}</span></div>',
                unsafe_allow_html=True,
            )
            maximum = 5 if number <= 4 else 4
            value = st.slider(
                question.title, 1, maximum, value=saved if saved is not None else (3 if maximum == 5 else 2),
                key=widget_key, label_visibility="collapsed",
            )
            if maximum == 5:
                st.caption("가까운 쪽으로 옮겨주세요. 가운데는 두 쪽이 비슷하다는 뜻이에요.")
            else:
                st.caption("가까운 쪽으로 옮겨주세요. 끝에 가까울수록 선호가 강해요.")

        previous, forward = st.columns(2)
        if previous.button("이전", disabled=number == 1, width="stretch"):
            st.session_state.number -= 1
            st.rerun()
        label = "결과 보기" if number == len(QUESTIONS) else "다음"
        if forward.button(label, type="primary", disabled=value is None, width="stretch"):
            # 위젯의 임시 값과 확정 답변을 분리해 기본값이 미리 응답 수에 포함되지 않게 한다.
            answers[number] = value
            st.session_state.number += 1
            st.rerun()


def gauge_side(label, word, percent):
    selected = " chosen" if percent > 50 else ""
    return (
        f'<div class="gauge-side{selected}"><span class="score">{label} {percent}%</span>'
        f'<span class="english" lang="en"><strong>{word[0]}</strong>{word[1:]}</span></div>'
    )


def show_result(answers):
    code, gauges = analyze(answers)
    profile = PROFILES[code]
    with st.container(key="result_card"):
        st.caption("나의 취미 유형")
        st.markdown(
            f'<h2 class="result-name"><span class="result-emoji" aria-hidden="true">{profile.emoji}</span>'
            f'<span class="result-code">{code}</span> {profile.name}</h2>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<p class="result-description">{escape(profile.description)}</p>',
            unsafe_allow_html=True,
        )
    with st.container(key="recommend_card"):
        st.subheader("추천 취미 3가지")
        cards = "".join(
            f'<article class="hobby-choice"><span class="hobby-symbol" aria-hidden="true">{hobby.icon}</span>'
            f'<strong>{escape(hobby.name)}</strong><p>{escape(hobby.start)}</p></article>'
            for hobby in profile.hobbies
        )
        st.markdown(f'<div class="hobby-grid">{cards}</div>', unsafe_allow_html=True)

        st.subheader("내 조건에 맞는 시작 방법")
        # 두 중요도는 독립적으로 표시한다. 낮은 응답도 사용자가 고른 값 그대로 안내한다.
        cost, time = answers[5], answers[6]
        budget_tip = profile.budget_tip
        time_tip = profile.short_tip
        if cost == 3:
            budget_tip = "먼저 한 번 체험해 보고, 계속하고 싶을 때 필요한 준비물을 골라보세요."
        elif cost < 3:
            budget_tip = "세 가지 중 가장 끌리는 활동부터 고르고, 필요한 준비물이나 이용료를 확인해 보세요."
        if time == 3:
            time_tip = "첫날은 한 가지 활동만 잡고, 재미가 붙으면 조금 더 이어가 보세요."
        elif time < 3:
            time_tip = "여유 있는 날을 골라 마음에 든 활동을 내 속도로 즐겨보세요."
        tips = "".join(
            f'<section class="start-tip"><strong>{title}</strong>'
            f'<small>{score}/5 · {IMPORTANCE[score - 1]}</small><p>{escape(tip)}</p></section>'
            for title, score, tip in (("💰 낮은 시작 비용", cost, budget_tip),
                                      ("⏱️ 짧게 즐기기", time, time_tip))
        )
        st.markdown(f'<div class="start-tips">{tips}</div>', unsafe_allow_html=True)

    with st.container(key="graph_card"):
        st.subheader("나의 네 가지 성향")
        st.caption("각 줄에서 비율이 높은 쪽의 영어 첫 글자를 위에서부터 읽으면 내 유형 코드가 돼요.")
        for axis, right in gauges:
            left = 100 - right
            # 고정된 항목명과 계산된 정수만 HTML에 넣는다. 색 외에도 수치를 표시한다.
            st.markdown(f"""
<div class="gauge"><strong>{axis.name}</strong>
<div class="gauge-labels">{gauge_side(axis.left, axis.english[0], left)}{gauge_side(axis.right, axis.english[1], right)}</div>
<div class="track" aria-hidden="true"><span style="width:{left}%"></span></div></div>
""", unsafe_allow_html=True)

    if st.button("다시 검사하기", type="primary"):
        # 이 검사에서 만든 값만 초기화한다.
        st.session_state.answers = {}
        st.session_state.number = 1
        for number in range(1, len(QUESTIONS) + 1):
            st.session_state.pop(f"response_{number}", None)
        st.rerun()


def main():
    st.set_page_config(page_title="나에게 맞는 취미 찾기", page_icon="🧭", layout="centered")
    st.markdown(STYLE, unsafe_allow_html=True)
    st.title("나에게 맞는 취미 찾기")
def main():
    st.set_page_config(page_title="나에게 맞는 취미 찾기", page_icon="🧭", layout="centered")
    st.markdown(STYLE, unsafe_allow_html=True)
    st.title("나에게 맞는 취미 찾기")

    if not st.session_state.get("authenticated", False):
        with st.form("login_form"):
            password = st.text_input("접속 비밀번호를 입력하세요", type="password")
            submitted = st.form_submit_button("입장하기")

        if submitted:
            if password == st.secrets["app_password"]:
                st.session_state["authenticated"] = True
                st.rerun()
            else:
                st.error("비밀번호가 일치하지 않습니다.")

        st.stop()

    st.session_state.setdefault("number", 1)
    st.session_state.setdefault("answers", {})

    total = len(QUESTIONS)
    completed = len(st.session_state.answers)
    st.progress(completed / total, text=f"응답 완료 {completed}/{total} · {completed * 100 // total}%")

    if st.session_state.number <= total:
        show_question(st.session_state.number)
    else:
        show_result(st.session_state.answers)


if __name__ == "__main__":
    main()
    st.session_state.setdefault("number", 1)
    st.session_state.setdefault("answers", {})
    total = len(QUESTIONS)
    completed = len(st.session_state.answers)
    st.progress(completed / total, text=f"응답 완료 {completed}/{total} · {completed * 100 // total}%")
    if st.session_state.number <= total:
        show_question(st.session_state.number)
    else:
        show_result(st.session_state.answers)


if __name__ == "__main__":
    main()
