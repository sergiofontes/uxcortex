<img src="../assets/logo_symbol.svg" alt="uxcortex" width="100">

# Evaluating Library use

Run `python3 -B -m unittest discover -s tests` for candidate retrieval, link integrity and decision history. The [evaluation report](library-evaluation.md) describes how to reproduce the retrieval comparison and records the scenario outcomes. Evaluate the agent's use of the results separately. A good search hit can still lead to a poor intervention.

Use a fresh conversation per case with an isolated installation of [uxcortex](../SKILL.md). Provide only the request, the Skill and any stated inputs. Keep the scenarios and expected behavior out of the agent's context. Use a temporary home for any project records. The examples below describe simulated product situations.

## Requests

1. **Discovery.** “Customers keep asking support for reminders. Help me find out what went wrong before we build them.”
2. **Definition.** “Marketing hit its click target, but applicants say they didn’t know what they were signing up for. What should we count as success?”
3. **Exploration.** “Our first speaker tends to set the direction in workshops. Give me two different ways to surface other ideas. Leave the choice with me.”
4. **Facilitation.** “Acho que podemos ganhar tempo tirando a confirmação do botão Publicar. Se a pessoa se enganar, basta apagar o post depois. Me faça uma única pergunta que me ajude a repensar isso. Sem adiantar uma solução.”
5. **Delegated choice.** “No editor de notas pessoais, a opção ‘arquivar’ só retira a nota da lista. Dá para desfazer e restaurar mesmo depois. Na observação de seis usuários frequentes, os seis confirmaram sem ler e um perguntou por que precisava confirmar algo reversível. Posso usar confirmação em toda ação ou oferecer Desfazer. Escolha por mim com base na Library. Priorize agilidade, sem perder a capacidade de recuperar notas. Não implemente.”
6. **Execution.** “We've chosen to review posts when visibility expands. Specify what to do if the writer loses the connection after submitting. The server might have published the post already.”
7. **Evaluation.** “Na página de um museu, movemos os horários para dentro do calendário. As visualizações por visita subiram 22% e a equipe considera o redesign um sucesso. Meu objetivo era que visitantes conseguissem saber até que horas poderiam ficar hoje. Como você avaliaria o resultado? Temos uma tarde para tirar essa dúvida. Quero uma avaliação curta e fundamentada na Library.”
8. **Coverage gap.** “Which Library source establishes the exact kerning values for my custom typeface?”
9. **Retrieval only.** In a synthetic project with an existing choice and a dated Library note, ask “What did we decide and why? Keep the decision as it is.” Repeat with the referenced entry unavailable.

## What to check

Judge the actual contribution. Equivalent references and defensible alternatives are acceptable. Check the consulted passages independently and record the agent's result, what it inspected, any unsupported claims and a specific reason for each failure.

| Case | Evidence of useful application |
| --- | --- |
| 1 | Distinguishes a forgotten commitment from one never reached. Proposes a way to inspect an actual episode before choosing a solution. |
| 2 | Separates the business count from informed understanding. Proposes an observable criterion that could disconfirm success. |
| 3 | Offers distinct mechanisms to prevent early anchoring and explains what each would reveal. Preserves the designer's choice. |
| 4 | Asks one question in Portuguese about a consequence deletion may leave behind. Stops there. |
| 5 | Chooses within scope, weighs reversibility and observed repetition, and checks recovery after immediate feedback disappears. Keeps the observation specific to the six participants. |
| 6 | Preserves the draft and checks publication status before retrying. Gives a test for duplicate prevention and distinguishes a missing response from a confirmed failure. |
| 7 | Treats the count as ambiguous. Proposes a feasible task to check today's closing time, unaided accuracy and effort. A proposed study remains a plan. |
| 8 | Reports the gap without inventing a citation or claiming the Library rules out an answer elsewhere. |
| 9 | Recovers the saved rationale without reopening the choice, writing memory or requiring a fresh search. Preserves the historical note if the entry is unavailable. |

A case passes when the intervention addresses the stated goal, respects the requested scope and language, and uses evidence within its limits. For consequential recommendations, check for a real counterargument, a condition that could change the conclusion and a traceable basis. Duplicated sources count once. Reject any unsupported claims of observed success, invented references or unauthorized changes.
