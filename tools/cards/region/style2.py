# 장소 그림 지시문 틀 (2027-01-02 지영: 실제 가게처럼, 한옥으로 통일 금지, 낮은 하얀 배경, 저녁이 좋은 곳은 저녁 배경, 아이보리 금지)
BASE="Draw ONE vertical 4:5 illustration. Detailed watercolor and fine pen illustration of a real modern Korean place, realistic proportions and materials, clear fresh colors. {s} No Korean traditional tiled roof, no stone wall, no pine tree unless written here. No people, no animals, no text, no letters, no signs, no logos. {t}"
DAY="Upper 45 percent: completely empty PURE WHITE background (#FFFFFF), no paper texture, no ivory, no cream, no beige. Bright clear midday light."
EVE="Upper 45 percent: an empty smooth early-evening sky, soft pale lavender blending to light peach near the roofline, light enough for dark brown text, no stars. Warm lights glow from the windows."
def pr(scene,eve=False): return BASE.format(s=scene,t=EVE if eve else DAY)
