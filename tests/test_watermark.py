from PIL import Image
from veripixel.watermark import embed_image, extract_image

def test_image_round_trip(tmp_path):
    source=tmp_path/'source.png'; marked=tmp_path/'marked.png'
    Image.new('RGB',(100,100),(120,130,140)).save(source)
    embed_image(str(source),str(marked),'VPX-DEMO-123','demo-key')
    assert extract_image(str(marked),'demo-key') == 'VPX-DEMO-123'
    assert extract_image(str(marked),'wrong-key') is None
    assert extract_image(str(source),'demo-key') is None
