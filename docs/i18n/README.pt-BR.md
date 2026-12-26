<p align="center" dir="ltr">
  <a href="../../README.fa.md">فارسی</a> · <a href="../../README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.es.md">Español</a> · <strong>Português&nbsp;(Brasil)</strong> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.hi.md">हिन्दी</a>
</p>

<h1 align="center"><img src="../../assets/senpai-academy.png" width="100%" alt="SenPai Academy"></h1>

<p align="center"><strong>Aprenda o que quiser com seu próprio agente de IA</strong></p>

<p align="center" dir="ltr">
  <a href="https://github.com/NousResearch/hermes-agent"><img src="../../assets/agents/hermesagent.svg" width="138" height="32" alt="Hermes Agent"></a>
  <a href="https://github.com/anthropics/claude-code"><img src="../../assets/agents/claudecode-color.svg" width="131" height="32" alt="Claude Code"></a>
  <a href="https://github.com/anomalyco/opencode"><img src="../../assets/agents/opencode.svg" width="113" height="32" alt="OpenCode"></a>
  <a href="https://github.com/openai/codex"><img src="../../assets/agents/codex-color.svg" width="83" height="32" alt="Codex"></a>
  <a href="https://github.com/google-gemini/gemini-cli"><img src="../../assets/agents/geminicli-color.svg" width="117" height="32" alt="Gemini CLI"></a>
  <a href="https://github.com/cline/cline"><img src="../../assets/agents/cline.svg" width="74" height="32" alt="Cline"></a>
</p>

**[Baixar o pacote inicial](https://github.com/MatinSenPai/senpai-academy/releases/download/v0.7.0/academy-starter.zip)** · [▶ Vídeo em inglês · 58 s](https://matinsenpai.github.io/senpai-academy/?v=0.7.0#film) · [فارسی](https://matinsenpai.github.io/senpai-academy/fa.html?v=0.7.0#film)

Descompacte o ZIP. Para começar, bastam os arquivos Markdown e seu agente de IA. O Python é opcional.

Abra a pasta do projeto em um assistente que leia arquivos Markdown. Peça que ele leia [AGENTS.md](../../AGENTS.md) e conte o que você quer aprender. Você pode escolher separadamente o idioma das explicações, das fontes e das anotações. Para ver o menu completo, peça as opções ou digite `/academy`.

Se só tiver acesso ao chat, cole as instruções de [CHAT.md](../../adapters/CHAT.md) e explique seu objetivo sem pedir que o agente abra arquivos.

<details>
<summary>Clonar exemplos e ferramentas opcionais sem o histórico completo</summary>

```sh
git clone --depth 1 --single-branch https://github.com/MatinSenPai/senpai-academy.git
cd senpai-academy
```

</details>

## Experimente uma atividade

Se estiver começando do zero, peça “Mostre um exemplo curto e depois me deixe tentar um passo”. Para ir direto à prática, use esta mensagem.

```text
Leia AGENTS.md. Tenho dez minutos para praticar Python. Crie uma lista de pedidos de uma loja e me peça para contar os clientes distintos. Espere minha tentativa antes de mostrar qualquer código. Não salve nada.
```

Você pode começar direto com uma dúvida ou um exercício. Se travar, peça “Só uma dica, por favor. Quero tentar de novo.”

Você também pode treinar uma entrevista, interpretar um gráfico de física ou pedir um diálogo em francês.

## Monte um curso

O mentor ajuda a definir seu objetivo e apresenta uma proposta curta. Depois de aprová-la, você decide se quer fazer uma avaliação de nível. Em seguida, recebe uma visão geral do percurso e os detalhes do primeiro capítulo.

## Continue de onde parou

É possível estudar só pelo chat. Para salvar seu progresso, autorize o uso de uma pasta privada fora do projeto ou de uma subpasta do seu [cofre do Obsidian](../../OBSIDIAN.md). Peça que o mentor registre sua tentativa e as dicas recebidas. Ao voltar, diga o nome do curso. Se preferir, peça um resumo para colar na próxima conversa. Quando concluir o curso, você decide se quer revisões nas próximas visitas.

Se precisou de uma dica, tente resolver um novo exercício sem ajuda. Você pode concluir o curso sem o desafio final. Para demonstrar domínio, precisa passar pelo desafio.

[Relatar um problema ou sugerir uma melhoria](https://github.com/MatinSenPai/senpai-academy/issues/new/choose) · [AGENTS.md](../../AGENTS.md) · [Privacy](../../PRIVACY.md) · [Apache 2.0](../../LICENSE)

<p align="center"><a href="#start">Comece</a> · <a href="#uses">Usos</a> · <a href="#lesson">Prática</a> · <a href="#course">Curso</a> · <a href="#notebook">Retomar</a> · <a href="#faq">FAQ</a></p>

<a id="start"></a>

## Comece aqui

1. Baixe e extraia o pacote inicial ou use as instruções para chat.
2. Abra no seu agente a pasta que contém `AGENTS.md`.
3. Explique seu objetivo e o que quer conseguir fazer sozinho.

Você não precisa instalar Python nem Obsidian para começar. Seu agente precisa ter acesso ao próprio modelo.

<a id="uses"></a>

## O que você pode aprender?

| Objetivo | Exemplo |
| --- | --- |
| Programação | Aprenda Python ou Rust com um projeto pequeno e escreva o primeiro passo. |
| Idiomas | Pratique francês ou inglês em conversas e receba correções depois da tentativa. |
| Escola e universidade | Estude física, matemática ou um resumo de pesquisa separando evidências e hipóteses. |
| Exames | Resolva problemas novos e parecidos com as respostas ocultas. |
| Redes e computação | Acompanhe uma requisição HTTP ou um pacote de rede passo a passo. |
| Habilidades sociais | Simule entrevistas ou conversas difíceis com feedback concreto. |

<a id="lesson"></a>

## Uma prática curta

Se você está começando, peça “Mostre um exemplo curto e depois me deixe tentar um passo”. O agente deve esperar sua tentativa. Se travar, peça uma dica e tente novamente.

<a id="course"></a>

## Como funciona um curso longo?

Para um objetivo sério, o mentor mostra primeiro um Blueprint visível e espera sua aprovação. Depois pergunta **separadamente** se pode criar a pasta do curso no Academy, mostrando o caminho, os registros e a opção de continuar só no chat. Após a aprovação do armazenamento, pergunta separadamente se você quer notas de estudo vinculadas ou um caderno contínuo. Em seguida pergunta se você já tem Obsidian ou se quer uma proposta de instalação. Nada é escrito ou instalado sem sua aprovação explícita. Markdown comum continua disponível.

O projeto de programação fica separado dos registros do curso. Criar arquivos, executar código e instalar ferramentas exigem permissões próprias. Uma pergunta curta ou um exercício não obriga a fazer todo o cadastro do curso.

<a id="notebook"></a>

## Pause e volte depois

Escolha um handoff copiável ou autorize uma pasta privada fora do projeto. Se não quiser arquivos, continue no chat e com Markdown. Tentativas e dicas só são salvas depois da sua aprovação. Não compartilhe arquivos nem histórico de aprendizagem sem decidir isso.

<a id="faq"></a>

## Perguntas frequentes

<details><summary>O agente se lembra de mim automaticamente?</summary>

Não. Não existe sincronização automática entre agentes. Pasta do curso, notas e Obsidian são opções separadas que exigem autorização. Revise os arquivos antes de compartilhar.
</details>

<details><summary>Posso usar outro agente?</summary>

Sim. Use um agente que leia a pasta do projeto ou `CHAT.md`. Peça que leia `AGENTS.md` e informe claramente se não tiver acesso.
</details>

<details><summary>O desafio final é obrigatório?</summary>

Você pode terminar o curso sem fazê-lo. Para confirmar domínio, é necessário passar por um desafio final independente.
</details>

## Contribuição

MatinSenPai mantém este projeto. Envie bugs e sugestões como Issue. Não envie Pull Requests.
<a id="guide"></a>

## Guia do projeto

Consulte o protocolo, as permissões e a privacidade nos links abaixo. [Protocol](../../SPEC.md) · [Permissions](../../docs/PERMISSIONS.md) · [Privacy](../../PRIVACY.md) · [Teaching skills](../../skills/README.md)

<a id="contributing"></a>

## Contribuição

MatinSenPai mantém este projeto. Envie erros e sugestões como Issue, não como Pull Request.

<a id="license"></a>

## Licença

SenPai Academy usa a licença Apache-2.0. [LICENSE](../../LICENSE)
