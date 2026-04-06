import cv2
import subprocess
import os
import numpy as np
import sys

def image_to_svg(input_path):
    print("\n--- INICIANDO PROCESSO ---")

    # Verificar imagem
    if not os.path.exists(input_path):
        print(" Caminho inválido!")
        return

   
    temp_dir = os.environ.get("TEMP", ".")
    temp_pbm = os.path.join(temp_dir, "temp.pbm")
    output_path = os.path.join(os.getcwd(), "resultado.svg")
    potrace_path = os.path.join(os.getcwd(), "potrace.exe")

    print(" Temp:", temp_pbm)
    print(" Output:", output_path)

       if not os.path.exists(potrace_path):
        print(" potrace.exe não encontrado na pasta!")
        return

       file_bytes = np.fromfile(input_path, dtype=np.uint8)
    img = cv2.imdecode(file_bytes, cv2.IMREAD_GRAYSCALE)

    if img is None:
        print(" Falha ao carregar imagem.")
        return

    print(" Imagem carregada")

   
    _, thresh = cv2.threshold(img, 180, 255, cv2.THRESH_BINARY)

  
    if not cv2.imwrite(temp_pbm, thresh):
        print(" Erro ao salvar PBM")
        return

    if not os.path.exists(temp_pbm):
        print(" PBM não foi criado")
        return

    print(" PBM criado")

 
    result = subprocess.run(
        [potrace_path, temp_pbm, "-s", "-o", output_path],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print(" Erro no potrace:")
        print(result.stderr)
        return

    print(" Vetorização concluída")
    try:
        if os.path.exists(temp_pbm):
            os.remove(temp_pbm)
            print(" Temp removido")
    except:
        print(" Não conseguiu remover temp (ok)")

    print("\n SVG PRONTO:")
    print(output_path)



caminho = input(" Cole o caminho da imagem: ").strip().strip('"')

try:
    image_to_svg(caminho)
except Exception as e:
    print("\n ERRO CRÍTICO:")
    print(e)

input("\nPressione ENTER para sair...")
