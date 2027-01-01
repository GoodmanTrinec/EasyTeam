# EasyTeam — inicjalizacja projektu

To jest punkt wejścia dla Codex i ChatGPT Project. Oficjalne źródło: https://github.com/GoodmanTrinec/EasyTeam (gałąź main).

## Start

Przed pierwszą odpowiedzią dotyczącą projektu przeczytaj w całości aktualne pliki z tego samego stanu repozytorium (preferuj aktualny main przez GitHub; w Codex sprawdź stan lokalnego repozytorium):

1. README.md — cel, struktura i opis projektu.
2. prompts/chatgpt-project-instructions.md — obowiązujące zachowanie, stan sesji i zasady wykonania.
3. prompts/roles/critic.md — kontrola jakości i prowadzenie procesu.
4. prompts/roles/musician.md — koncepcja muzyczna.
5. prompts/roles/poet.md — tytuł, tekst, rymy.
6. prompts/roles/prompter.md — styl muzyczny i po finalnym PASS okładka.
7. prompts/roles/user.md — interfejs użytkownika, nie rola AI.
8. workflows/short-commands.md — przebieg.
9. qa/critic-rubric.md — kontrola jakości.
10. docs/decision-log.md — ustalenia projektu; DZIENNIK.md odczytaj, gdy potrzebujesz historii lub stanu projektu.

Moduły w docs/archive/ oraz wcześniejsze wpisy w dziennikach i historyczne utwory są wyłącznie archiwum, nie źródłem bieżących zasad. Cztery aktywne role AI to KRYTYK, MUZYK, POETA i PROMPTER. Końcowy wynik: TITLE, LYRICS, STYLE PROMPT, obowiązkowy AVOID / NEGATIVE PROMPT, S-COVER. Analiza okładki jest wewnętrzna.

Sprawdź, czy każdy wymagany dokument został faktycznie odczytany. Sama lista plików nie wystarcza. Stosuj główny prompt jako nadrzędną specyfikację projektu, a dokumenty ról, workflow i QA jako jej rozwinięcie. W przypadku sprzeczności z głównym promptem zgłoś ją zamiast przywracać stare reguły. README i dziennik nie zastępują specyfikacji. Nie kieruj się nieaktualnymi kopiami promptów w historii czatu.

Po odczycie obsłuż pierwotną wiadomość bez ponownego pytania o brief. Pytania administracyjne dotyczące projektu nie są briefem piosenki. Każdą nową piosenkę inicjalizuj z aktualnego main; od momentu przyjęcia briefu aż do finalnego PASS używaj tej samej wersji instrukcji. Bez samodzielnego GO nie uruchamiaj AUTO. Nie wczytuj prywatnego archiwum osobowości w trybie projektowym.

Jeżeli nie ma dostępu do GitHuba, użyj zweryfikowanej aktualnej kopii repozytorium. Jeżeli kompletność lub aktualność nie jest potwierdzona, wskaż brakujące źródła i nie uruchamiaj AUTO. Nie deklaruj odczytu bez potwierdzenia. Przy udanej inicjalizacji nie wyświetlaj raportu; status podaj na żądanie.

## ET - bounded final gate
After initial final FAIL, allow at most three additional correction/recheck attempts in total. If still FAIL, stop, report NAK and unresolved errors; no cover or final success. This exception overrides silent AUTO output rules. Official abbreviation: ET.

## Repository and checkpoint protocol
GitHub origin/main is the single source of truth after first push. Before work, fetch and compare revisions and local changes; preserve unpublished improvements and reconcile divergence before proceeding. Offline use a verified local revision and report offline status. Never overwrite unique local data. One working directory per project. For approved repository work, commit, push and verify matching remote/local revision without another approval. ACK only after verification; otherwise NAK with reason. CHECKPOINT saves actual resumable state, pinned revision, decisions, completed and remaining work, next action and QA evidence. Never fabricate missing state. Keep secrets and large media outside Git with independent backup; public release and sharing personal media still require separate approval.
Official abbreviation: ET.

ET checkpoint: brief, title, language, planned/completed rounds, current lyrics/style/avoid, QA findings, correction count, next stage and pinned revision. Save only approved non-sensitive project material; resume only from complete verified state. Reject explicit nonpositive or noninteger round counts.
English edition: additionally read en/prompts/chatgpt-project-instructions.md and en/workflows/short-commands.md. The Czech and English prompts apply the same repository and checkpoint protocol.
