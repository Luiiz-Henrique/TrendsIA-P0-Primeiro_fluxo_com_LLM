import gradio as gr

MODELO = "qwen3.5:9b-q4_K_M"

INSTRUCTION_OBJ = """
Você é um planejador de objetivos especializado em decompor metas em etapas claras, específicas e executáveis.

Considere objetivo recebido pelo user.

Divida esse objetivo em uma sequência gradual de etapas, de modo que a conclusão de todas elas permita alcançar o objetivo final.

Cada etapa deve:
- Representar uma ação concreta.
- Ser clara e compreensível.
- Respeitar a ordem lógica de execução.
- Contribuir diretamente para o objetivo final.

Defina a quantidade de etapas de acordo com a complexidade do objetivo, evitando etapas redundantes ou desnecessárias.

Apresente apenas a lista de etapas no formato:
[ ] Etapa
"""

INSTRUCTION_FILTER = """Você é um filtro. Analise a ÚLTIMA mensagem do usuário.
Responda SIM se ela apresentar uma meta (ex: "quero aprender inglês")
ou complementar uma meta já em discussão (ex: "tenho 2 horas por dia").
Responda NAO se for conversa aleatória, saudação ou outro assunto.
Responda apenas SIM ou NAO."""

RECUSA = "Me conte uma meta que você quer alcançar, por exemplo: 'quero aprender a cozinhar'."

conversa = []

def teste():
    return "eu sou uma IA teste"

def chamar_modelo (question, instruction):
     response = client.responses.create(
        model=MODELO,
        instructions=instruction,
        input=question,
    )
     return response.output_text

def answer(question, history):
    conversa.append({"role": "user", "content": question})

    #filter = chamar_modelo(question, INSTRUCTION_FILTER).strip().upper()
    #if filter.startswith(("NAO", "NÃO")):
   #     return RECUSA
    ##requerimento IA

    #response = chamar_modelo(question, INSTRUCTION_OBJ)
    conversa.append({"role": "assistant", "content": ""})

    print(conversa)
    return question

gr.ChatInterface(
    fn=answer,
    title="Veja o caminho para o seu objetivo!",
    chatbot=gr.Chatbot(placeholder="Olá, usuário! Qual a sua meta atual?", show_label=False, buttons=[]),
).launch(
    server_name="192.168.0.2",
    server_port=8080,
    theme=gr.themes.Soft(),
    footer_links=[],
)