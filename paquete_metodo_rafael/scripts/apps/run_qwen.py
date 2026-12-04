import modal, sys, io
from pathlib import Path
from PIL import Image
src=Image.open('/workspace/rafael_gag_atropello/ciclo_glimmer/foto_nueva_1080x1920.png').convert('RGB')
pad=Image.new('RGB',(1088,1920)); pad.paste(src,(4,0)); b=io.BytesIO(); pad.save(b,'PNG')
E=modal.Cls.from_name('qwen-edit-rafael','Editor')()
P={'A':'Remove the man and the black chair completely. Keep the green car, the BYD building, the sky, the trees and the road exactly the same, same camera, same framing, same lighting. Fill the area with the car front bumper, license plate area and asphalt road naturally.',
   'B':'Remove the man, the black chair and the green car completely. Keep the BYD building, the sign, the sky, the trees, the street and the asphalt road exactly the same, same camera, same framing, same lighting. Show empty asphalt road where the car was.'}
k=sys.argv[1]
out=E.editar.remote(b.getvalue(),P[k],int(sys.argv[2]) if len(sys.argv)>2 else 7)
Image.open(io.BytesIO(out)).crop((4,0,1084,1920)).save(f'/workspace/rafael_gag_atropello/ciclo_glimmer/placa_{k}.png'); print('ok',k)
