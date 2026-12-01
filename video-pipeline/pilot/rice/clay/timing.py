from itertools import accumulate

EXPOSURES_PER_SECOND=6
FPS=24
RESOLUTION=1080
LENGTHS=(4,4,5,6,6,5,6,5,7,5,6,5,8)
STARTS=tuple(accumulate((0,*LENGTHS[:-1])))
TOTAL=sum(LENGTHS)

# Story-time label, caption, and exact time of the review frame within each shot.
SHOTS=(
    ("", "밥 한 공기", 1.50),
    ("", "이 밥은 어디에서 왔을까요?", 1.75),
    ("봄", "볍씨를 뿌리면\n작은 모가 자라요.", 3.67),
    ("5월 말~6월 초", "어린 모를 논에 옮겨 심어요.\n이걸 모내기라고 해요.", 4.0),
    ("여름", "농부는 논에 물을 대고\n벼가 잘 자라도록 돌봐요.", 1.83),
    ("여름에서 가을로", "이삭이 나오고\n이삭에 달린 낟알이 익어 가요.", 3.58),
    ("10월", "다 익은 벼를 베고\n이삭에서 낟알을 떼어 내요.", 4.53),
    ("수확 뒤", "거둔 낟알은\n먼저 잘 말려요.", 2.64),
    ("말린 뒤", "겉껍질을 벗기면 현미,\n현미를 더 깎으면 흰쌀이 돼요.", 4.42),
    ("포장 뒤", "쌀은 가게를 거쳐\n우리 집 부엌에 와요.", 2.5),
    ("밥 짓는 시간", "쌀을 씻고 물을 넣어\n밥을 지어요.", 4.72),
    ("점심시간", "봄부터 이어진 손길이\n오늘 밥 한 공기에 담겨요.", 2.67),
    ("", "한 공기에 담긴 시간과 정성\n음식은 소중한 자원이에요.", 3.25),
)

def stamp(seconds):
    return f"{int(seconds)//60:02}:{int(seconds)%60:02}"
