 Data Automation Scripts 🚀

Conjunto de scripts em Python desenvolvido para automatizar tarefas cotidianas e manipulação de documentos.

 📋 Projeto Atual: Redação Automatizada de Certificados

Este script foi criado para automatizar a ocultação (redação/blur) de dados sensíveis e confidenciais em múltiplos arquivos PDF de certificados profissionais e acadêmicos simultaneamente.

 🛠️ Tecnologias e Bibliotecas
* **Python 3**
* **PyMuPDF (fitz)** — Utilizado para manipulação avançada, busca de padrões de texto e aplicação das máscaras nos PDFs.

 📋 Pré-requisitos
Antes de executar o script, instale a biblioteca necessária:

pip install pymupdf

 🔧 Como Usar

1. Coloque os arquivos PDF que deseja processar na pasta indicada pelo script.
2. Execute o script principal:

python redact_certificates.py

3. Os novos arquivos PDF serão gerados com as informações sensíveis borradas/tarjadas automaticamente.