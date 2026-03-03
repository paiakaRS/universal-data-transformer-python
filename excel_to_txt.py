import pandas as pd
import sys
import os
import traceback
import csv
import warnings
from bs4 import BeautifulSoup

warnings.filterwarnings("ignore")

def executar_conversao():
    pasta_app = os.path.dirname(os.path.realpath(sys.argv[0]))
    caminho_log = os.path.join(pasta_app, "erro_conversor.txt")

    try:
        if len(sys.argv) < 2:
            return

        caminho_entrada = sys.argv[1]
        caminho_csv = os.path.splitext(caminho_entrada)[0] + ".csv"
        
        df = None

        # 1. TENTA LER COMO EXCEL REAL (.XLSX OU .XLS BINÁRIO)
        try:
            # Lemos sem header para manter a estrutura original
            df = pd.read_excel(caminho_entrada, header=None)
        except Exception:
            # 2. SE FALHAR, TRATA COMO O HTML DE ONTEM (BEAUTIFULSOUP)
            with open(caminho_entrada, 'r', encoding='utf-8', errors='ignore') as f:
                soup = BeautifulSoup(f, 'lxml')
            dados = []
            for linha in soup.find_all('tr'):
                colunas = [c.get_text(strip=True) for c in linha.find_all(['td', 'th'])]
                if colunas: dados.append(colunas)
            df = pd.DataFrame(dados)

        if df is not None:
            df = df.astype(str)
            # 3. FORMATAÇÃO INTELIGENTE (REGRAS DE ONTEM)
            for col in df.columns:
                nums = pd.to_numeric(df[col], errors='coerce')
                for i, val in nums.items():
                    if pd.notnull(val):
                        orig = df.at[i, col].strip()
                        # ID longo (8+ dígitos sem ponto) fica inteiro
                        if '.' not in orig and len(orig) >= 8:
                            df.at[i, col] = str(int(val))
                        # Valores financeiros ganham 0.00
                        else:
                            df.at[i, col] = f"{val:.2f}"

            # Limpeza de espaços e separadores internos
            df = df.replace(r'\s+', ' ', regex=True)
            df = df.replace(r';', ',', regex=True)

            # 4. EXPORTAÇÃO SEM ASPAS
            df.to_csv(caminho_csv, sep=';', index=False, header=False, 
                      encoding='cp1252', quoting=csv.QUOTE_NONE, 
                      escapechar=None, errors='replace')

    except Exception:
        with open(caminho_log, "a", encoding="utf-8") as f:
            f.write(f"Falha na conversao: {sys.argv[1] if len(sys.argv)>1 else '??'}\n")
            traceback.print_exc(file=f)
            f.write("-" * 40 + "\n")

if __name__ == "__main__":
    executar_conversao()
