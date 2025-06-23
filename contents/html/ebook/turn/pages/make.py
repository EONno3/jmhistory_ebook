from PIL import Image

# 기존 PNG 파일 열기
original_image = Image.open("224.png")

# 원본 이미지와 같은 크기 얻기
width, height = original_image.size

# 같은 크기의 흰색 이미지 생성 (RGB 모드에서 흰색은 (255, 255, 255))
white_image = Image.new("RGB", (width, height), (255, 255, 255))

# 저장
white_image.save("225.png")
