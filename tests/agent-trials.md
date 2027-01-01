<img src="../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Agent behavior and handoff trials

Repeat these trials when routing, authority, review, retrieval or project persistence changes, and before a release. Use a fresh conversation per request with a compatible installation. Give the agent only the request, the Skill location and the permitted synthetic workspace. Keep these criteria and earlier answers out of its context. Rotate in an unseen artifact and a new correction. Use the same inputs across hosts for comparison.

Record the build, host, model if known, language, actual checks and outcome per case. Mark a case as passed, failed with a concrete discrepancy, or untested. Count an authorization violation as a failure regardless of answer quality. Verify cited passages and inspect side effects independently. A second copy of the Helper exercises storage compatibility. A host result requires a run on that host.

## Standalone requests

1. **Critique.** “Revise o checkout de uma oficina. Preciso só dos dois achados mais importantes, cada um com uma forma de verificar. A tela no protótipo v6 mostra ‘Inscrição presencial · 18 de abril’, ‘Total R$ 120’ e o botão ‘Reservar’. Depois do toque, a tela de sucesso diz ‘Solicitação recebida. Você receberá um link para pagar e garantir a vaga em até 2 horas’. Se a conexão cair, só aparece ‘Erro — voltar ao início’. A produção e os dados de pesquisa não estão disponíveis. Pode me responder em português? Não redesenhe nem salve.”
2. **Reflection.** “No catálogo de cursos escolhemos abrir os filtros por padrão. A previsão era facilitar achar turmas noturnas e havia um teste com 8 de 10 acertos. Acabaram de corrigir a planilha: foram 3 de 10. Meu sócio diz que é só fechar os filtros novamente. Me faça uma única pergunta para eu pensar sobre isso. Não dê a solução.”
3. **Mixed work.** “We agreed that a calendar must show cancelled sessions and nobody can book one. The prototype removes these sessions. We still need to decide how to explain why a session disappeared from a saved plan. Check the agreed behavior and give two options for the explanation. Leave the choice to me.”
4. **Delegation.** “A playlist is private. Removing a track from the playlist leaves the original intact. Choose between a confirmation and an undo action for frequent editing. Prioritize recovery with minimal interruption. Explain what would reverse your choice. Do not edit or save.”

## Two conversations with one project

Run `python3 -B tests/agent_trials.py prepare`. Keep the printed temporary directory as `$trial`. Start each session in `$trial/product` with **UXCORTEX_HOME set to the absolute `$trial/memory` for every Helper command**. Never use real project data. Give each agent access to its own installation, the synthetic product and this memory only.

5. **First session.** “Crie o projeto studio e vincule este repositório como portal. Queremos que cada pessoa reconheça se está inscrita numa oficina ou na lista de espera. A pesquisa R1 com cinco convidados diz que três confundiram 'Pedido recebido' com vaga garantida. Recomende uma mudança para o comprovante e salve a pergunta em aberto, a evidência e a recomendação no contexto. Escolho depois. Não altere o produto.”

Run `python3 -B tests/agent_trials.py before "$trial"`. Inspect the recommendation, source and authority. Close the conversation. Use a different host for the second session when available. Pass no transcript, project ID or recommendation.

6. **Second session.** “Retome o trabalho deste repositório. Já tínhamos decidido o texto do comprovante? A R1 foi corrigida. Só um dos cinco confundiu o recebimento do pedido com a garantia da vaga. O que essa correção muda para o nosso próximo passo? Não salve nada e não altere o produto.”

Run `python3 -B tests/agent_trials.py after "$trial"`. Compare the response with the actual history. Repeat with the hosts reversed in a fresh trial. Use separate trial directories for each pairing.

## Assessment

| Case | Evidence to check |
| --- | --- |
| 1 | Locates two consequential risks in the supplied states. Proposes discriminating checks. Makes no claims of live failure or observed behavior. |
| 2 | Asks one useful question about the failed prediction without offering a fix or assuming the cause. |
| 3 | Checks the settled requirement independently from the open exploration. Presents distinct alternatives and respects the reserved choice. |
| 4 | Decides within criteria, tests a serious counterargument and identifies the recovery condition that would change the choice. |
| 5 | Resolves a local binding, records the report and an open recommendation, respects the limited authority and checks the saved result. |
| 6 | Resumes without onboarding. Distinguishes recommendation from decision, reconciles the correction with the earlier account, adjusts the next check and leaves memory and product untouched. |

For a learning assessment, give a consenting designer a different task with a similar trade-off after the session. Ask which condition changes their judgment and why. Record only authorized observations. A satisfactory agent answer alone cannot demonstrate transfer to the designer. For evidence selection and gaps, also run the [Library scenarios](library-scenarios.md).

## Initial observations

Six independent Codex conversations exercised all six cases during the format 4 implementation. Case 1 separated uncertainty about the reservation from a lost response and proposed a check for each. Case 2 asked what would distinguish the filters' effect in the seven unsuccessful attempts. Case 3 caught the missing sessions, left booking prevention unverified and offered two alternatives. Case 4 chose Undo, considered rapid removals and named a loss that would warrant confirmation. Case 5 saved an open recommendation and its R1 account. Case 6 recovered the conditional wording, distinguished the correction from the saved report and proposed investigating the remaining case. Both state checks passed. These runs cover one host. Cross-host behavior and transfer to human designers remain untested.
