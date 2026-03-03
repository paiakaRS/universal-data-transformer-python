import pdfplumber
import sys
import os

def converter_pdf_para_texto(caminho_pdf, caminho_saida):
    try:
        with pdfplumber.open(caminho_pdf) as pdf:
            texto_completo = ""
            for pagina in pdf.pages:
                texto_completo += pagina.extract_text() + "\n\n"

        with open(caminho_saida, "w", encoding="utf-8") as arquivo_texto:
            arquivo_texto.write(texto_completo)

        #print(f"Arquivo convertido com sucesso para: {caminho_saida}")
        return True
    except FileNotFoundError:
        #print(f"Erro: O arquivo {caminho_pdf} não foi encontrado.")
        return False
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: converter_pdf.exe <caminho_do_arquivo.pdf>")
        input("Pressione Enter para sair...")
    else:
        caminho_entrada = sys.argv[1]
        
        # (mesmo diretório, com extensão .txt)
        nome_arquivo, _ = os.path.splitext(caminho_entrada)
        caminho_saida = f"{nome_arquivo}.txt"

        if os.path.exists(caminho_entrada):
            converter_pdf_para_texto(caminho_entrada, caminho_saida)
        else:
            print(f"Erro: O arquivo '{caminho_entrada}' não existe.")
        
        #input("Conversão concluída. Pressione Enter para sair...")
