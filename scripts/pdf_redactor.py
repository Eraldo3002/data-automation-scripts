import os
import fitz  # PyMuPDF

def redigir_pdf(arquivo_entrada, arquivo_saida, termo_busca="CONFIDENCIAL"):
    if not os.path.exists(arquivo_entrada):
        print(f"Erro: O arquivo '{arquivo_entrada}' não foi encontrado.")
        return

    doc = fitz.open(arquivo_entrada)
    termo_encontrado = False

    for pagina in doc:
        retangulos_texto = pagina.search_for(termo_busca)
        for retangulo in retangulos_texto:
            termo_encontrado = True
            pagina.add_redact_annot(retangulo, fill=(0, 0, 0))
        pagina.apply_redactions()

    if termo_encontrado:
        doc.save(arquivo_saida)
        print(f"Sucesso! Arquivo protegido salvo em: {arquivo_saida}")
    else:
        print(f"O termo '{termo_busca}' não foi encontrado no documento.")
    
    doc.close()

if __name__ == "__main__":
    documento_teste = "teste.pdf"
    documento_saida = "teste_protegido.pdf"
    
    print("Iniciando processo de redação automatizada...")
    redigir_pdf(documento_teste, documento_saida, termo_busca="CPF")