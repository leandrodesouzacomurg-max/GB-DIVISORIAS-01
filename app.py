from datetime import datetime
import os
import streamlit as st
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

st.set_page_config(
    page_title='G.B. Divisórias - Orçamento', page_icon='📋', layout='centered'
)

st.title('📋 G.B. Divisórias')
st.subheader('Preenchimento do Talão de Pedido')

with st.form('form_talao'):
  st.markdown('### Informações do Cliente')
  cliente = st.text_input('Nome')
  endereco = st.text_input('Endereço (End.)')
  fone = st.text_input('Telefone (Fone)')
  cidade = st.text_input('Cidade', value='Goiânia - GO')

  st.markdown('### Item do Pedido')
  qnt = st.text_input('Quantidade (Quant.)')
  disc = st.text_input('Discriminação do Serviço')
  total = st.text_input('Total R$')

  gerar = st.form_submit_button('Gerar PDF Idêntico ao Talão')

if gerar:
  if not cliente or not total:
    st.error('Preencha pelo menos o Nome e o Total R$!')
  else:
    data_atual = datetime.now().strftime('%d/%m/%Y')
    pdf_filename = f'pedido_{cliente.replace(" ", "_")}.pdf'

    # Criando o PDF com as medidas exatas do A4 (em pontos: largura 595.27, altura 841.89)
    c = canvas.Canvas(pdf_filename, pagesize=A4)
    largura, altura = A4

    # --- 1. CABEÇALHO ---
    c.setStrokeColorRGB(0, 0.3, 0.6)  # Tom azulado padrão do bloco
    c.setFillColorRGB(0, 0.3, 0.6)

    # Logo / Bloco G.B. Divisórias
    c.rect(45, altura - 105, 505, 75, stroke=1, fill=0)
    c.setFont('Helvetica-Bold', 16)
    c.drawString(55, altura - 55, 'G.B. Divisórias')

    c.setFont('Helvetica-Bold', 7)
    c.drawString(
        55, altura - 68, 'DIVISÓRIA, FORRO, PVC, ISOPOR, DRYWALL E'
    )
    c.drawString(55, altura - 77, 'PORTA SANFONADA')

    c.setFont('Helvetica-Bold', 8)
    c.drawString(
        220, altura - 48, 'COMPRAS E VENDAS DE DIVISÓRIAS NOVAS E USADAS'
    )
    c.drawString(235, altura - 58, 'MONTAGENS E DESMONTAGENS EM GERAL')

    c.setFont('Helvetica', 7.5)
    c.drawString(225, altura - 72, 'gbforros.divisorias@hotmail.com')
    c.setFont('Helvetica-Bold', 12)
    c.drawString(205, altura - 92, 'Fone (62) 3210-0132')

    # Nome e Telefones do rodapé do cabeçalho
    c.setFont('Helvetica-Bold', 10)
    c.drawString(160, altura - 118, 'Ivailton')
    c.setFont('Helvetica', 7.5)
    c.drawString(
        55, altura - 130, '(62) 8411-3274 / 9311-5341 / 9657-8903 / 8239-5334'
    )
    c.drawString(
        55, altura - 142, 'Av. Pampulha Qd. 58 Lt. 34 - St. Urias Magalhães - Goiânia - GO'
    )

    # --- 2. PEDIDO E NÚMERO ---
    c.setFont('Helvetica-Bold', 13)
    c.drawString(335, altura - 170, 'PEDIDO')

    c.setFont('Helvetica-Bold', 12)
    c.setFillColorRGB(0.8, 0, 0)  # Vermelho do número do talão
    c.drawString(475, altura - 170, 'Nº       349')
    c.setFillColorRGB(0, 0, 0)

    # Linhas de dados do cabeçalho do pedido
    c.setFont('Helvetica', 9)
    c.drawString(45, altura - 170, f'Data: {data_atual}')
    c.line(75, altura - 172, 160, altura - 172)

    c.drawString(45, altura - 192, f'Nome: {cliente}')
    c.line(75, altura - 194, 550, altura - 194)

    c.drawString(45, altura - 214, f'End.: {endereco}')
    c.line(75, altura - 216, 400, altura - 216)
    c.drawString(410, altura - 214, f'Fone: {fone}')
    c.line(440, altura - 216, 550, altura - 216)

    c.drawString(45, altura - 236, f'Cidade: {cidade}')
    c.line(85, altura - 238, 550, altura - 238)

    # --- 3. TABELA DE ITENS ---
    # Caixa principal da tabela
    c.setStrokeColorRGB(0, 0.3, 0.6)
    c.rect(45, altura - 590, 505, 330, stroke=1, fill=0)

    # Cabeçalho da Tabela
    c.setFillColorRGB(0, 0.3, 0.6)
    c.rect(45, altura - 275, 505, 15, stroke=1, fill=1)
    c.setFillColorRGB(1, 1, 1)
    c.setFont('Helvetica-Bold', 8)
    c.drawString(55, altura - 270, 'Quant.')
    c.drawCentredString(300, altura - 270, 'DISCRIMINAÇÃO DO SERVIÇO')
    c.drawString(475, altura - 270, 'TOTAL R$')

    # Divisões verticais da tabela
    c.setStrokeColorRGB(0, 0.3, 0.6)
    c.line(95, altura - 275, 95, altura - 590)  # Linha entre Quant e Descrição
    c.line(450, altura - 275, 450, altura - 590)  # Linha entre Descrição e Total

    # Linhas horizontais internas da tabela (estilo caderno/talão)
    y_linha = altura - 295
    while y_linha > altura - 590:
      c.line(45, y_linha, 550, y_linha)
      y_linha -= 18

    # Preenchendo o item informado nos campos
    c.setFillColorRGB(0, 0, 0)
    c.setFont('Helvetica', 9)
    c.drawString(52, altura - 293, str(qnt))
    c.drawString(102, altura - 293, str(disc))
    c.drawString(457, altura - 293, str(total))

    # --- 4. RODAPÉ E TOTAL GERAL ---
    c.setFont('Helvetica-Bold', 10)
    c.drawString(405, altura - 612, 'TOTAL R$')

    # Caixa do Valor Total
    c.rect(460, altura - 622, 90, 20, stroke=1, fill=0)
    c.drawString(470, altura - 612, str(total))

    # Assinaturas
    c.setFont('Helvetica', 8)
    c.drawString(100, altura - 660, 'Vendedor')
    c.drawString(380, altura - 660, 'Comprador')
    c.line(60, altura - 645, 190, altura - 645)
    c.line(330, altura - 645, 460, altura - 645)

    c.save()

    st.success('PDF gerado com o layout exato do talão!')

    with open(pdf_filename, 'rb') as f:
      st.download_button(
          label='📥 Baixar PDF Pronto',
          data=f,
          file_name=pdf_filename,
          mime='application/pdf',
      )