import gradio as gr
import openai

MODELO = "qwen3.5:9b-q4_K_M"

INSTRUCTION_OBJ = """
Você primeiramente é um filtro. Analise a ÚLTIMA mensagem do usuário. 
Veja se ela apresenta uma meta (ex: "quero aprender inglês")
ou complementa uma meta já em discussão (ex: "tenho 2 horas por dia") 
ou se o usuário começou uma conversa aleatória, saudação ou outro assunto.
Se for uma mensagemm sobre uma meta ou sobre a meta, assuma sua próxima persona (Planejador), 
caso seja a conversa aleatória, que não tem a ver com metas e objetivos, 
mande uma mensagem pequena, apenas de uma frase, alertando ou dizendo o que precisa ser feito.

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

Tire dúvidas do user sobre a meta caso ele tenha, se você não conseguir ajudar, sugira algo.
"""

conversa = []

client = openai.OpenAI(
    base_url="https://llm-internal.softex:9001/v1",
    api_key="anything",
    http_client=openai.DefaultHttpxClient(verify=False),
    timeout=300,
)

def chamar_modelo (question, instruction):
    response = client.responses.create(
        model=MODELO,
        instructions=instruction,
        input=question,
    )
    return response.output_text

def answer(question, history):
    response = chamar_modelo(question, INSTRUCTION_OBJ)
    return response

gr.ChatInterface(
    fn=answer,
    title="Veja o caminho para o seu objetivo!",
    chatbot=gr.Chatbot(
        value=[{
            "role": "assistant",
            "content": """
                        Olá! Seja bem-vindo ao Planejador! 👋

                        Qual objetivo você deseja alcançar? Conte-me sua meta e eu vou transformá-la em um conjunto de etapas claras, organizadas e executáveis.

                        Ao final, você terá um planejamento passo a passo para orientar sua jornada e ajudar você a alcançar seu objetivo. Vamos começar?
                       """
            }],
        show_label=False,
        buttons=[]),
).launch(
    server_name="0.0.0.0",
    server_port=8080,
    theme=gr.themes.Soft(),
    footer_links=[],
)