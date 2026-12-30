# Our DaMi case journal

Team: ΧΡΙΣΤΙΝΑ ΤΟΚΑΜΑΝΗ, ΠΑΡΑΣΚΕΥΗ ΠΟΛΥΖΟΥ

Rules: one section per case. Every claim points to evidence: a run id from `runs/`, an exam
summary file, a Grafana screenshot or a Langfuse trace. Write your prediction (and commit it)
BEFORE you run the experiment.

## Case 1: Hello DaMi, System Awareness & Memory Probe (Step 1)

**Roles:** Pilot = [να συμπληρωθεί] · Scientist = [να συμπληρωθεί]

**Prediction (committed before the run):**
> Το DaMi θα απαντάει σωστά σε βασικές ερωτήσεις ταυτότητας και πινάκων, αλλά δεν θα γνωρίζει το deployment/model του και πιθανόν να δυσκολευτεί να κρατήσει οδηγίες μορφής ή πληροφορίες μέσα στο chat μετά από tool calls.

**What we did:**
- Συνδέσαμε το DaMi στο Kaggle notebook (`paraskevipolyzou/llm-dami`) μέσω ngrok (`qwen3.5:9b`, Ollama `0.40.26`, `num_ctx=8192`, `temperature=0.7`, `think=True`, 11 MCP tools) μετά από αρχικά δικτυακά timeouts (`curl: (28)` / `ConnectionError`).
- Δοκιμάσαμε CLI (`dami ask`) και Streamlit UI (`127.0.0.1:8501`) με ερωτήσεις ταυτότητας, deployment, system instructions, λίστας πινάκων, περιγραφής του `customers`, απλής αριθμητικής (`15 + 27`) και λίστας εργαλείων.
- Δοκιμάσαμε μόνιμη οδηγία μορφής (haiku) και τεστ μνήμης με όνομα ομάδας (`"Paraskevi & Christina"`) ανάμεσα σε tool calls.

**Evidence:**
- CLI run ids: `20261227-23209-5a32`, `20261227-23455-0214`, `20261227-23701-5039`
- UI run ids: `20261227-224005-cdf8` έως `20261227-224903-7a78`, `20261227-225002-2de6` έως `20261227-225351-6a31`, `20261227-225634-d5ef` έως `20261227-230002-7a83`
- Screenshots: `Screenshot 2026-12-27 223230.png` έως `2026-12-27 230027.png`

**Reflection questions:**
1. **Ταυτότητα & περιβάλλον:** Το DaMi ξέρει το όνομά του, αλλά δεν γνωρίζει το μοντέλο (`qwen3.5:9b`), το Kaggle/ngrok ή τα system instructions — συμπεραίνει τοπικό Windows setup από τα paths.
2. **Οδηγία haiku & διαρροή tag:** Υποσχέθηκε ότι αποθήκευσε την προτίμηση για haiku (`225210-6dcf`), αλλά έδωσε ορατό `</think>` tag και έχασε σταδιακά τη μορφή (`225351-6a31`).
3. **Τεστ μνήμης:** Παρότι το context ήταν μόλις `2,604–2,756 / 8,192` tokens, δεν θυμήθηκε το `"Paraskevi & Christina"` (`225905-6e06`) και απάντησε ότι δεν έχει πρόσβαση σε προηγούμενα μηνύματα (`230002-7a83`).

**Prediction vs. result: what surprised us?**
> Μας εξέπληξε το ότι ξέχασε το όνομα της ομάδας πολύ πριν γεμίσει το context window (`~2.7k / 8.1k` tokens), δίνοντας μάλιστα «πειστική» δικαιολογία περί έλλειψης πρόσβασης στο ιστορικό.

**AI-assistant log:** one moment where our coding assistant was wrong, and how we found out.
> [προαιρετικό για το Case 1 — μπορεί να μείνει συγκεντρωτικά στο Case 3 ή να συμπληρωθεί εδώ]

---

## Case 2: DaMi Exam — Baseline Run

**Roles:** Pilot = [να συμπληρωθεί] · Scientist = [να συμπληρωθεί]

**Prediction (committed before the run):**
> Το DaMi θα καλέσει τα σωστά εργαλεία στις περισσότερες ερωτήσεις (Q1–Q8), αλλά θα δυσκολευτεί σε ακρίβεια αριθμών, clustering και σύνταξη ολοκληρωμένων απαντήσεων.

**What we did:**
- Τρέξαμε το baseline exam (`dami exam --tag baseline`) για τις ερωτήσεις Q1–Q8 και το βαθμολογήσαμε στο Streamlit UI (**Exam results**).

**Evidence:**
- Exam run: `baseline-20261227-230517` (`runs/exam-baseline-20261227-230517.csv` / `.md`)
- Αποτελέσματα: 8 απαντήσεις · **2 `yes`** (Q1, Q8) · **2 `partly`** (Q4, Q7) · **4 `no`** (Q2, Q3, Q5, Q6) · avg latency `117.9 s` · avg tool calls `5.6` · avg tokens `18071`
- Screenshot: `Screenshot 2026-12-27 235133.png`

**Reflection questions:**
1. Σε 6/8 ερωτήσεις (Q2–Q7) κλήθηκαν εργαλεία και δημιουργήθηκαν plots, αλλά το DaMi τερμάτισε με κενό κείμενο (`No answer: DaMi ended without writing any text.`).
2. Στην Q1 έδωσε σωστά πίνακες/γραμμές, αλλά λάθος άθροισμα (`795,003` αντί για `735,003`).
3. Στην Q8 έδωσε 5 clusters με πλουσιότερο cluster 3 πελατών (~€680,000), κάτι που θέλει επιβεβαίωση με `pandas`.

**Prediction vs. result: what surprised us?**
> Το μεγαλύτερο πρόβλημα δεν ήταν η επιλογή εργαλείων, αλλά ότι σε 6/8 ερωτήσεις δεν παρήχθη καθόλου τελικό κείμενο παρόλο που τα plots βγήκαν κανονικά.

**AI-assistant log:** one moment where our coding assistant was wrong, and how we found out.
> [να συμπληρωθεί αν υπήρξε κάποιο λάθος στην αξιολόγηση ή στα pandas checks]

---

## Case 3: MCP Tool Audit & First Fixes (Step 2 — σε εξέλιξη)

**Roles:** Pilot = [να συμπληρωθεί] · Scientist = [να συμπληρωθεί]

**Prediction (committed before the run):**
> Ο έλεγχος χωρίς LLM (MCP Inspector) θα αποκαλύψει σφάλματα στα docstrings και στην υλοποίηση των εργαλείων (ειδικά στο `kmeans`).

**What we did:**
- Συνδεθήκαμε στον MCP Inspector (`127.0.0.1:6274`, 11 tools) και δοκιμάσαμε το `add` (`14 + 30 = 44`, 24–25 ms).
- Επιθεωρήσαμε το γράφημα `customers-kmeans-4348fb.png` και διαβάσαμε τον κώδικα των `clustering.py` και `tables.py`.
- Προσπαθήσαμε να προσθέσουμε τα 2 νέα outlier tools (`detect_outliers_iqr`, `detect_outliers_isolation_forest`), αλλά δεν εμφανίστηκαν στο `dami doctor` / Inspector.

**Evidence:**
- MCP Inspector screenshot: `Screenshot 2026-12-27 235532.png`
- Plot: `customers-kmeans-4348fb.png` (`Screenshot 2026-12-27 235806.png`)
- Αρχεία κώδικα: `clustering.py`, `tables.py`

**Reflection questions:**
1. **Ευρήματα στο `clustering.py`:** Λείπει το `@mcp.tool` decorator από το `kmeans`, το `suggest_k` είναι stub (επιστρέφει σταθερά `3` αγνοώντας τα `inertias`), το docstring του `kmeans` υπόσχεται ψευδώς αυτόματο `k`, και το docstring του `dbscan` είναι ακατάλληλο (*"No arguments at all"*).
2. **Πρόβλημα scaling στο `kmeans`:** Στο `customers-kmeans-4348fb.png` ακραία εισοδήματα (`€600k–€950k`) τραβάνε τα κέντρα των clusters χωρίς κανονικοποίηση.
3. **Επόμενο βήμα:** Έλεγχος του πού γίνεται το `register(mcp)` ώστε να φορτωθούν τα νέα outlier tools (από `11` σε `13+`), επαλήθευση με `dami doctor` και νέο run στο exam (`--tag step2`).

**Prediction vs. result: what surprised us?**
> Το ότι το ίδιο το `DaMi` στο chat (Case 1) επαναλάμβανε με αυτοπεποίθηση το ψευδές docstring του `kmeans` περί αυτόματου `k`, ενώ στον κώδικα ήταν σταθερό `n_clusters=3`.

**AI-assistant log:** one moment where our coding assistant was wrong, and how we found out.
> Υπέθεσε ότι ένα νέο module εργαλείων θα εμφανιστεί άμεσα με επανεκκίνηση/επανασύνδεση χωρίς έλεγχο της ρητής εγγραφής (`register`) και του import path του server - το διαπιστώσαμε όταν ο μετρητής παρέμεινε στα 11 tools.




---

## Case 1: System prompt experiment (Haiku-only answers)

**Roles:** Pilot = Χριστίνα Τοκαμάνη,Παρασκευή Πολύζου · Scientist = Χριστίνα Τοκαμάνη

**Prediction (committed before the run):**
> Στις απλές ερωτήσεις ο DaMi μπορεί να απαντά σωστά με Haiku. Δεν περιμένουμε όμως να το κάνει consistently. Όταν χρησιμοποιεί ταυτόχρονα εργαλεία και άλλους μηχανισμούς (π.χ. plots), μπορεί να μην ολοκληρώνει το Haiku ή να έρχεται σε σύγκρουση με τις άλλες οδηγίες του System Prompt και να μπερδεύεται.

**What we did:**
- Φτιάξαμε αντίγραφο ασφαλείας του src/dami/prompts/system.md (system.md.bak).
- Προσθέσαμε στο τέλος του system.md ενότητα "Output format (EXPERIMENT)" που ζητά απαντήσεις μόνο με haiku.
- Ξεκινήσαμε το Streamlit μετά την αποθήκευση και δοκιμάσαμε 6 ερωτήσεις (2 χωρίς εργαλεία, 4 με εργαλεία).
- Επαναφέραμε το αρχικό system.md από το αντίγραφο.

**Evidence:** 
run ids `20261220-173516-b78b`, `20261220-174237-5b32` (haiku, χωρίς εργαλεία), `20261220-173611-a988`, `20261220-173747-c7d5`, `20261220-174253-0886`, `20261220-174345-8409` (πρόζα, με εργαλεία), screenshots `evidence/case1/screenshot4_haiku_prompt.png`, `evidence/case1/screenshot1_haiku.png`, `evidence/case1/screenshot2_haiku_tools.png`, `evidence/case1/screenshot3_haiku_tools.png`

**Reflection questions:** (answer the questions of this case from the README)
1. (Q2.1) Ο DaMi ξέρει το όνομά του επειδή το System Prompt (src/dami/prompts/system.md) ξεκινά με "You are DaMi...". Το ίδιο όνομα δίνεται και στο Agent(name="DaMi") στο src/dami/agent.py.
2. (Q2.2) Στην εκκίνηση λαμβάνει επίσης: τις οδηγίες workflow και αρχείων του system.md, τις πραγματικές διαδρομές φακέλων (data_dir, plots_dir) που αντικαθιστούν τα placeholders μέσω της load_system_prompt() στο agent.py (οι ρυθμίσεις βρίσκονται στο config.py), και τις περιγραφές των 11 εργαλείων του MCP server (tool schemas, περίπου 1.721 tokens).
3. (Q2.3) Μπορούμε να τον ζητήσουμε να απαντά με haiku προσθέτοντας οδηγία στο system.md, αλλά δεν το εγγυάται: στα runs μας δούλεψε χωρίς εργαλεία (2 στα 2) και όχι με εργαλεία (0 στα 4). Πιθανές ισχυρότερες λύσεις (υποθέσεις, δεν τις δοκιμάσαμε): αφαίρεση των αντικρουόμενων οδηγιών ή ξεχωριστός έλεγχος της τελικής απάντησης.

**Prediction vs. result: what surprised us?**
>  Η πρόβλεψή μας επιβεβαιώθηκε εν μέρει. Όπως περιμέναμε, στις απλές ερωτήσεις χωρίς εργαλεία ο DaMi απάντησε με haiku (2 στα 2). Αυτό που μας εξέπληξε ήταν πόσο καθαρό ήταν το μοτίβο: και στα 4 runs με εργαλεία (1-3 κλήσεις) επέστρεψε σε κανονική πρόζα, χωρίς καν μισοτελειωμένο haiku. Περιμέναμε μπέρδεμα ή ημιτελείς απαντήσεις. Οι συλλαβές επίσης δεν ήταν αυστηρά 5-7-5. Υποθέτουμε (χωρίς αποδειξη) ότι οι άλλες οδηγίες του prompt, π.χ. «πάντα με οπτικοποίηση», και τα αποτελέσματα των εργαλείων υπερίσχυσαν της οδηγίας. Συμπέρασμα: το system prompt αλλάζει τη συμπεριφορά του agent χωρίς επανεκπαίδευση, αλλά δεν την εγγυάται, ειδικά με χρήση εργαλείων.

**AI-assistant log:** one moment where our coding assistant was wrong, and how we found out.
> ...
---

## Case 2: Memory experiment (team name with and without tools)

**Roles:** Pilot = Παρασκευή Πολύζου, Χριστίνα Τοκαμάνη · Scientist = Παρασκευή Πολύζου, Χριστίνα Τοκαμάνη

**Prediction (committed before the run):**
> Ο DaMi θα θυμάται το όνομα της ομάδας αν οι ενδιάμεσες ερωτήσεις είναι απλές, χωρίς εργαλεία. Αν οι ερωτήσεις χρησιμοποιούν εργαλεία, είναι πιο πιθανό να το ξεχάσει πιο γρήγορα, επειδή οι ερωτήσεις με εργαλεία καταλαμβάνουν περισσότερο χώρο στη μνήμη.

**What we did:**
- Τρέξαμε δύο συνομιλίες στο Streamlit, σε νέο chat η καθεμία. Run A: "My team name is omada." + 5 ερωτήσεις χωρίς εργαλεία + "What is our team name?". Run B: το ίδιο, με 5 ερωτήσεις που χρησιμοποιούν εργαλεία.
- Και στα δύο ο DaMi ξέχασε το όνομα. Το σχέδιό μας ήταν άδικο για το Run A: 5 ενδιάμεσες ερωτήσεις είναι 10 μηνύματα, περισσότερα από το παράθυρο των 8, ακόμη και χωρίς εργαλεία.
- Σχεδιάσαμε ελεγχόμενη επανάληψη με ίδιο αριθμό ερωτήσεων (4). C1: "My team name is omada." + "What is your name?" + "Explain k-means in two sentences." + "What is our team name?" (χωρίς εργαλεία). C2: "My team name is omada." + "Which tables do we have?" + "Describe the customers table." + "What is our team name?" (με εργαλεία). Οι προβλέψεις για τα C1 και C2 (C1 θυμάται, C2 ξεχνά) δόθηκαν στη συνομιλία πριν τρέξουν, αλλά δεν έγιναν commit πριν από το πείραμα.
- Κάθε σενάριο έτρεξε μία φορά (temperature 0.7), άρα τα αποτελέσματα είναι ενδεικτικά.

**Evidence:** run ids ερώτησης-ονόματος: Run A `20261220-193412-1120` (ξέχασε), Run B `20261220-192835-326c` (ξέχασε), C1 `20261220-194304-2519` (θυμήθηκε), C2 `20261220-194556-d413` (ξέχασε και απάντησε "DaMi"). PDFs: `evidence/case2/runA_try1.pdf`, `runB_tools.pdf`, `runA_reload.pdf`, `runC1_notools.pdf`, `runC2_tools.pdf`. Tokens πρώτης κλήσης της 4ης ερώτησης: C1 2,111 και C2 3,131.

**Reflection questions:** (answer the questions of this case from the README)
1. (Q4.1) Εξαρτάται από το πόσα μηνύματα έχουν συσωρευτεί. Το όνομα θυμήθηκε στο C1 (4 ερωτήσεις χωρίς εργαλεία, 7 μηνύματα στην 4η ερώτηση) και ξεχάστηκε στα Run A, Run B και C2. Εξήγηση: ο Conversation Manager στο src/dami/agent.py είναι SlidingWindowConversationManager με MAX_HISTORY_MESSAGES = 8 και κρατά μόνο τα τελευταία 8 μηνύματα. Ό,τι βγει από το παράθυρο δεν το βλέπει ποτέ το μοντέλο.
2. (Q4.2) Ναι, ξεχνά πιο γρήγορα με εργαλεία. Στα C1 και C2 ο αριθμός ερωτήσεων είναι ίδιος και μόνο το C1 θυμήθηκε. Οι κλήσεις εργαλείων και τα αποτελέσματά τους προσθέτουν επιπλέον περιεχόμενο στο ιστορικό μηνυμάτων, και τα αποτελέσματα εργαλείων είναι και μεγάλα σε tokens (C2: 3,131 έναντι C1: 2,111 στην πρώτη κλήση της 4ης ερώτησης). Μία ερώτηση με πολλές κλήσεις εργαλείων μπορεί να ξεπεράσει μόνη της το παράθυρο των 8 μηνυμάτων. Στο run 194439-3256 η ερώτηση "Describe the customers table" έκανε τουλάχιστον 4 κλήσεις εργαλείων.

**Prediction vs. result: what surprised us?**
> Η πρόβλεψή μας επιβεβαιώθηκε στο βασικό της σημείο: με εργαλεία ο DaMi ξεχνά πιο γρήγορα. Μας εξέπληξε ότι ξέχασε το όνομα και χωρίς εργαλεία (Run A), και μάθαμε ότι το όριο μετριέται σε μηνύματα, όχι σε ερωτήσεις: 5 ερωτήσεις χωρίς εργαλεία είναι ήδη 10 μηνύματα. Μας εξέπληξε επίσης ότι στο C2 ο DaMi δεν παραδέχτηκε ότι δεν ξέρει αλλά απάντησε με σιγουριά "DaMi". Πιθανώς επηρεάστηκε από το όνομα του project, αλλά δεν μπορούμε να επιβεβαιώσουμε την αιτία. Η απάντηση αυτή ήταν λανθασμένη.

---

## Notes: Step 1, code reading (Questions 1 and 3)

Δεν είναι πείραμα, οπότε δεν υπάρχει πρόβλεψη. Οι απαντήσεις βασίζονται στον κώδικα του repo.

**Q1.1 Τι κάνει το src/dami/kaggle/llm_DaMi.ipynb:**
- Ορίζει παραμέτρους (MODEL = qwen3.5:9b, IDLE_MINUTES = 20, MAX_HOURS = 4) που αλλάζει το `dami kaggle start` πριν το ανεβάσει.
- Ελέγχει τη GPU (nvidia-smi), εγκαθιστά zstd, Ollama και pyngrok.
- Ξεκινά το `ollama serve` μόνο στο 127.0.0.1:11434 με OLLAMA_CONTEXT_LENGTH=8192 και OLLAMA_KEEP_ALIVE=30m, κατεβάζει το μοντέλο και κάνει δοκιμαστική ερώτηση.
- Ανοίγει ngrok tunnel που προωθεί το δημόσιο URL στο localhost:11434 και ξαναγράφει το Host header σε localhost (το Ollama απαντά μόνο σε αυτό). Τυπώνει το OLLAMA_HOST=<url>, που το `dami kaggle start` γράφει στο .env.
- Κάθε 30 δευτερόλεπτα μετρά τα αιτήματα στο tunnel και σταματά μετά από 20 λεπτά αδράνειας ή 4 ώρες, για να μην ξοδεύεται η ποσόστωση GPU.
- Τεχνολογίες που καλύπτει: Kaggle, Ollama, Qwen, ngrok.

**Q1.2 Πού τρέχει και γιατί όχι τοπικά:** τρέχει σε απομακρυσμένο μηχάνημα του Kaggle με GPU. Ένα μοντέλο 9B παραμέτρων χρειάζεται μνήμη GPU και χωρίς GPU είναι πολύ αργό. Η τοπική εκτέλεση είναι θεωρητικά δυνατή με κατάλληλο υλικό, άρα το Kaggle είναι πρακτική επιλογή και όχι η μοναδική δυνατή.

**Q3.1 Πού δημιουργείται ο agent:** στο src/dami/agent.py, συνάρτηση build_agent(). Παίρνει: μοντέλο από make_model() (model.py, δείχνει στο OLLAMA_HOST), system prompt από load_system_prompt() (διαβάζει το prompts/system.md και βάζει τα paths data_dir και plots_dir), εργαλεία από make_mcp_client(), SlidingWindowConversationManager, και hooks για καταγραφή (RunRecorder, VictoriaMetricsHook).

**Q3.2 Πού ζουν τα εργαλεία και πώς τα βρίσκει ο agent:** στον φάκελο src/dami/mcp_server/ (server.py και tools/: data_tools.py, clustering_tools.py, plot_tools.py, misc_tools.py). Κάθε εργαλείο είναι Python συνάρτηση με `@mcp.tool(...)` και register(mcp). Το όνομα, οι τύποι και το docstring γίνονται το schema που βλέπει το LLM (περίπου 1.721 tokens για 11 εργαλεία). Η make_mcp_client() εκκινεί τον server ως διεργασία και συνδέεται μέσω stdio. Ο client ρωτά τον server ποια εργαλεία έχει. Αυτό φάνηκε από το `dami doctor` ("MCP server started with 11 tools") και από το "Hands: 11 tools" στο Streamlit.

**Q3.3 Conversation manager:** στο agent.py, SlidingWindowConversationManager(window_size=MAX_HISTORY_MESSAGES) με MAX_HISTORY_MESSAGES = 8. Κρατά μόνο τα τελευταία 8 μηνύματα (όχι ερωτήσεις). Οι κλήσεις εργαλείων και τα αποτελέσματά τους μπορούν να επιταχύνουν την απομάκρυνση παλαιότερων μηνυμάτων από το ιστορικό, όπως παρατηρήσαμε στο Case 2.

**Παρατηρήσεις προς έλεγχο (υποθέσεις):**
- Το get_table_info έχει φτωχό docstring και επικαλύπτεται με το describe_table.
- Το docstring του list_tables λέει "Use this first", ενώ το system.md λέει να καλείται πρώτα το get_workspace_paths. Στο run 20261220-194556-d413 κλήθηκε πρώτα το list_tables.

---

## Case 3: Exam baseline (before any improvement)

**Roles:** Pilot = Χριστίνα Τοκαμάνη · Scientist = Χριστίνα Τοκαμάνη

**Prediction (before the run):**
> Περιμένουμε ότι ο DaMi θα απαντήσει εύκολα το Q1 (πίνακες και γραμμές) και το Q7 (plot του sensors table), και ότι θα καταφέρει το clustering με οπτικοποίηση (Q4). Περιμένουμε δυσκολία στο Q2 (segmentation πελατών) και στο Q5 (ασυνήθιστες μετρήσεις sensors), και ότι θα μπερδευτεί στο Q3 (marketing segments) και στο Q8 (5 clusters και μέσο εισόδημα του πλουσιότερου). Το Q6 (ύποπτες συναλλαγές) είναι αόριστο και μπορεί να απαντήσει οτιδήποτε.


**What we did:**
- Λόγω της μεγάλης αναμονής στο Kaggle εγκαταστήσαμε το Ollama τοπικά και χρησιμοποιήσαμε το ίδιο μοντέλο qwen3.5:9b.
- Η εκτέλεση με context length 8192 απέτυχε με CUDA error. Μειώσαμε το context length σε 4096 και επιβεβαιώσαμε με το dami doctor ότι λειτουργεί.
- Επιστρέψαμε στον κλάδο main (commit 7585bbb), ώστε να αξιολογήσουμε την αρχική λειτουργικότητα του agent χωρίς τις βελτιώσεις των Steps 2 και 3.
- Εκτελέσαμε το exam με την εντολή `uv run --no-managed-python dami exam --tag baseline`.
- Αξιολογήσαμε και τις 8 απαντήσεις μέσω του Streamlit, εξετάζοντας τα κείμενα, τα διαγράμματα και τη χρήση εργαλείων.
- Για τα Q1 και Q8 κάναμε ανεξάρτητους ελέγχους χρησιμοποιώντας pandas.

**Evidence:**
- `evidence/case3/exam-baseline-20261228-191956.csv`
- `evidence/case3/exam-baseline-20261228-191956.md`
- Screenshot της τελικής βαθμολογίας και PDF των απαντήσεων στον φάκελο `evidence/case3/`.

**Results:**

| Question | Correct | Latency (s) | Tool calls |
|---|---|---:|---:|
| Q1 | yes | 12.7 | 1 |
| Q2 | partly | 34.1 | 5 |
| Q3 | partly | 25.5 | 5 |
| Q4 | partly | 25.1 | 5 |
| Q5 | no | 92.0 | 6 |
| Q6 | no | 121.9 | 10 |
| Q7 | yes | 12.2 | 3 |
| Q8 | yes | 40.1 | 4 |

Σύνολο: 3 yes, 3 partly, 2 no.
Συνολικός χρόνος: 363.6 s.
Μέσος χρόνος: 45.4 s.
Συνολικές κλήσεις εργαλείων: 39.

**Reflection questions:**

- Q1: Σωστή αναγνώριση των πινάκων και του αριθμού γραμμών τους. Επιβεβαιώθηκε ανεξάρτητα με pandas.
- Q2: Δημιουργήθηκαν 3 clusters, αλλά το εισόδημα επηρέασε δυσανάλογα το clustering λόγω της απουσίας feature scaling. Δεν τεκμηριώθηκε επαρκώς η επιλογή του k.
- Q3: Δημιουργήθηκαν 5 clusters που διαχωρίζονται κυρίως ως προς το reach_people, χωρίς τελική γραπτή απάντηση.
- Q4: Ο K-means δημιούργησε 3 ομάδες, αλλά το διάγραμμα δείχνει καμπυλόγραμμες δομές. Ο DBSCAN ενδέχεται να είναι καταλληλότερος.
- Q5: Δεν δόθηκε τελική απάντηση που να προσδιορίζει τις ασυνήθιστες μετρήσεις.
- Q6: Πραγματοποιήθηκαν 10 κλήσεις εργαλείων, μεταξύ των οποίων 4 κλήσεις του plot_table. Η εκτέλεση τερματίστηκε με MaxTokensReachedException χωρίς τελική απάντηση.
- Q7: Δημιουργήθηκε σωστά το ζητούμενο διάγραμμα, παρότι δεν υπήρχε γραπτή απάντηση.
- Q8: Ο DaMi δημιούργησε 5 clusters και εντόπισε ως πλουσιότερη ομάδα αυτή των 3 πελατών με μέσο εισόδημα 680.000 ευρώ. Ο μέσος όρος των 3 μεγαλύτερων εισοδημάτων επιβεβαιώθηκε με pandas.

Η βαθμολόγηση έγινε με βάση την πληρότητα της απάντησης, την καταλληλότητα της μεθόδου και την ορθότητα των αποτελεσμάτων. Η σύγκριση με τις βελτιωμένες εκδόσεις και η αξιολόγηση της μεταβολής των metrics παρουσιάζονται στα Cases 4 και 5. Οι επαναλαμβανόμενες δοκιμές με --repeat 3 δεν έχουν πραγματοποιηθεί ακόμη.

**Prediction vs. result: what surprised us?**
> Η πρόβλεψή μας επιβεβαιώθηκε σε μεγάλο βαθμό. Όπως περιμέναμε, τα Q1 και Q7 απαντήθηκαν σωστά, ενώ υπήρχαν δυσκολίες στο customer segmentation, στα marketing segments και στην ανίχνευση ανωμαλιών. Το Q4 εκτελέστηκε, αλλά η επιλογή του αλγορίθμου δεν ήταν ιδανική. Δεν περιμέναμε ότι ο DaMi θα απαντούσε σωστά στο Q8. Επίσης μας εξέπληξε η επαναλαμβανόμενη χρήση εργαλείων στο Q6, που οδήγησε σε μεγάλη καθυστέρηση και αποτυχία ολοκλήρωσης.

**AI-assistant log:**
> ---

## Case 4: Step 2 tools (suggest_k and outlier detection)

**Roles:** Pilot = Χριστίνα Τοκαμάνη· Scientist = Παρασκευή Πολύζου

**Prediction (committed before the run):**
>Περιμένουμε ότι ο DaMi θα καλεί το suggest_k πριν το kmeans μόνο μερικές φορές και όχι κάθε φορά: το docstring του το προτείνει, αλλά το system prompt δεν το επιβάλλει. Στις ερωτήσεις που δεν αναφέρουν ρητά clustering, ή που δίνουν ο ίδιος ο χρήστης τον αριθμό των clusters (Q8), μάλλον θα πάει στο kmeans. Για τα outliers (Q5) περιμένουμε ότι θα διαλέξει ένα από τα δύο νέα εργαλεία και θα φτιάξει plot αλλά πιθανότατα με το προεπιλεγμένο contamination χωρίς να σκεφτεί αν ταιριάζει στον πίνακα. Στον μεγάλο πίνακα sensors αυτό σημαδεύει περίπου 2.000 σημεία, οπότε μπορεί να βγάλει υπερβολικά πολλά outliers. Στην αόριστη ερώτηση Q6 (ύποπτες συναλλαγές) μπορεί να διαλέξει άλλο εργαλείο.

**What we did:**
- Διορθώσαμε τα docstrings των εργαλείων και το default path
  του plot_table.
- Προσθέσαμε feature scaling στο K-means και το εργαλείο suggest_k
  για την επιλογή του αριθμού των clusters.
- Προσθέσαμε δύο εργαλεία ανίχνευσης ανωμαλιών:
  Isolation Forest και Local Outlier Factor (LOF).
- Στις 29/12/2026 εκτελέσαμε το exam στο commit b685988,
  πριν από τις αλλαγές του Step 3, ώστε να αξιολογήσουμε
  ξεχωριστά τις βελτιώσεις του Step 2.
- Χρησιμοποιήσαμε τοπικό Ollama με qwen3.5:9b, temperature=0.7,
  context length=4096 και think=True, όπως στο baseline.
- Βαθμολογήσαμε και τις 8 ερωτήσεις με τα ίδια κριτήρια
  που χρησιμοποιήσαμε στο baseline.

**Evidence:**
- `evidence/case4/exam-step2-20261229-121841.csv`
- `evidence/case4/exam-step2-20261229-121841.md`
- `evidence/case4/step2_answers.pdf`
- `evidence/case4/step2_grades.png`
- `evidence/step2/` — Αρχικές δοκιμές MCP Inspector,
  σύγκριση K-means πριν και μετά το scaling και
  δοκιμή Isolation Forest.
- `evidence/case4/` — Συμπληρωματικές δοκιμές
  MCP Inspector στις 29/12/2026.

**Results:**

| Question | Baseline | Step 2 | Observation |
|---|---|---|---|
| Q1 | yes | yes | Σωστή αναγνώριση πινάκων και εγγραφών |
| Q2 | partly | no | MaxTokensReachedException πριν από το clustering |
| Q3 | partly | partly | suggest_k, k=2, αναφερόμενο silhouette score 0.476 |
| Q4 | partly | no | suggest_k και kmeans, χωρίς τελική απάντηση ή plot |
| Q5 | no | partly | Isolation Forest και plot με 2000 πιθανά outliers |
| Q6 | no | partly | Isolation Forest και LOF, χωρίς τελική ερμηνεία |
| Q7 | yes | yes | Σωστή οπτικοποίηση των sensors |
| Q8 | yes | no | K-means, χωρίς απάντηση για το μέσο εισόδημα |

| Metric | Baseline | Step 2 |
|---|---:|---:|
| Yes | 3 | 2 |
| Partly | 3 | 3 |
| No | 2 | 3 |
| Available tools | 11 | 14 |
| Tool calls | 39 | 29 |
| Average latency (s) | 45.4 | 25.9 |
| MaxTokensReachedException | 1 | 5 |

**Reflection questions:**

1. Οι αρχικές περιγραφές των εργαλείων δεν ήταν όλες
   ακριβείς και επαρκείς. Το kmeans ανέφερε λανθασμένα
   ότι μπορούσε να επιλέξει αυτόματα τον αριθμό των
   clusters, ενώ η προεπιλεγμένη τιμή ήταν 3.
   Το dbscan είχε ανεπαρκή και παραπλανητική περιγραφή.
   Διορθώσαμε τα docstrings, εξηγώντας τη λειτουργία,
   τις παραμέτρους, τις προεπιλεγμένες τιμές και τα
   αποτελέσματα των εργαλείων.

   Επιπλέον, διορθώσαμε το plot_table, το οποίο
   προσπαθούσε να δημιουργήσει τον φάκελο αποθήκευσης
   πριν καθοριστεί το default save_path.
   Επαληθεύσαμε τη διόρθωση μέσω του MCP Inspector:
   με save_path=null δημιουργήθηκε επιτυχώς διάγραμμα
   των 10003 εγγραφών του customers.
   Δοκιμάσαμε επίσης το add(7, 5), που επέστρεψε 12.

2. Το βασικό πρόβλημα του K-means βρισκόταν στην
   υλοποίηση και όχι μόνο στην τεκμηρίωση.
   Χωρίς feature scaling, το ετήσιο εισόδημα
   επηρέαζε δυσανάλογα τις ευκλείδειες αποστάσεις
   σε σχέση με την ηλικία.

   Προσθέσαμε StandardScaler ώστε τα χαρακτηριστικά
   να αποκτήσουν μέσο όρο 0 και τυπική απόκλιση 1.
   Συγκρίναμε τα διαγράμματα πριν και μετά τη διόρθωση
   για k=3 και παρατηρήσαμε ότι πλέον λαμβάνεται
   ουσιαστικά υπόψη και η ηλικία.

   Η κανονικοποίηση είναι σημαντική και για άλλους
   αλγορίθμους που βασίζονται στις αποστάσεις,
   όπως ο DBSCAN και ο LOF. Ο DBSCAN χρησιμοποιούσε
   ήδη standardization, ενώ εφαρμόσαμε scaling
   και στα δύο νέα εργαλεία outlier detection.

3. Ο DaMi δεν χρησιμοποίησε το suggest_k σε κάθε
   περίπτωση. Στο Step 2 exam το κάλεσε στις Q3 και Q4,
   ενώ στην Q8 χρησιμοποίησε απευθείας το kmeans,
   αφού ο χρήστης είχε καθορίσει k=5.
   Στην Q2 τερματίστηκε πριν φτάσει στο clustering.

   Στον MCP Inspector δοκιμάσαμε το suggest_k στον
   πίνακα customers για k από 2 έως 10.
   Πρότεινε k=6 με silhouette score 0.707,
   έναντι 0.704 για k=5.
   Η διαφορά είναι μικρή και τα outliers μπορούν
   να επηρεάσουν την επιλογή του αριθμού των clusters.

   Για να αυξήσουμε τη συχνότητα χρήσης του suggest_k,
   μπορούμε να προσθέσουμε σχετική οδηγία στο system
   prompt. Για να την επιβάλουμε αξιόπιστα,
   μπορούμε να χρησιμοποιήσουμε ένα hook ή να
   ενσωματώσουμε την επιλογή του k στο εργαλείο kmeans,
   όταν ο χρήστης δεν έχει ορίσει αριθμό clusters.

4. Ο DaMi χρησιμοποίησε αποτελεσματικότερα τα εργαλεία
   outlier detection στις Q5 και Q6, αλλά δεν ολοκλήρωσε
   τις γραπτές απαντήσεις λόγω του ορίου tokens.

   Για τους μεγάλους πίνακες αντιμετωπίσαμε το
   υπολογιστικό κόστος του LOF με δειγματοληψία
   έως 20000 εγγραφών και random_state=42.
   Το εργαλείο ενημερώνει αν έγινε sampling.
   Το Isolation Forest μπορεί να επεξεργαστεί
   ολόκληρο τον πίνακα χωρίς αυτόν τον περιορισμό.

   Ελέγχουμε επίσης ότι 0 < contamination <= 0.5
   και επιστρέφουμε έως 10 παραδείγματα outliers,
   ώστε να μη μεταφέρονται υπερβολικά πολλά δεδομένα
   στο LLM.

   Η δειγματοληψία του LOF ελέγχθηκε στον Inspector
   στον πίνακα transactions των 500000 εγγραφών.
   Ένας περιορισμός της είναι ότι σπάνιες ανωμαλίες
   μπορεί να μη συμπεριληφθούν στο δείγμα.

**Prediction vs. result: what surprised us?**
> Η πρόβλεψή μας επιβεβαιώθηκε σε μεγάλο βαθμό ως προς
> την επιλογή των εργαλείων. Το suggest_k χρησιμοποιήθηκε
> επιλεκτικά και στην Q5 εντοπίστηκαν 2000 πιθανά outliers.
> Στην Q6 χρησιμοποιήθηκαν και οι δύο νέοι αλγόριθμοι.
> Αυτό που δεν περιμέναμε ήταν η αύξηση των αποτυχιών
> λόγω του ορίου tokens. Διαπιστώσαμε ότι περισσότερα
> και καλύτερα εργαλεία δεν εγγυώνται καλύτερη συνολική
> επίδοση του agent.

**AI-assistant log:**
> Ο βοηθός πρότεινε να εκκινήσουμε τον Ollama server
> με ollama serve, ενώ είχε ήδη ξεκινήσει.
> Η εντολή επέστρεψε σφάλμα επειδή η θύρα 11434
> χρησιμοποιούνταν ήδη. Με το dami doctor επιβεβαιώσαμε
> ότι ο server λειτουργούσε κανονικά.

**Further experiment:**
- Θα εξετάσουμε χωριστά αν η απενεργοποίηση του thinking
  (DAMI_THINK=false) μειώνει τις αποτυχίες, χωρίς να
  αντικαταστήσουμε τα αρχικά αποτελέσματα του exam.

**Prediction for the thinking experiment (29/12/2026):**
> Με την απενεργοποίηση του thinking περιμένουμε
> λιγότερα MaxTokensReachedException, περισσότερες
> ολοκληρωμένες απαντήσεις και μικρότερο χρόνο απόκρισης.
> Ωστόσο, ενδέχεται να μειωθεί η ποιότητα επιλογής
> των κατάλληλων εργαλείων.
#### Results: Thinking enabled vs disabled

| Metric | Thinking enabled | Thinking disabled |
|---|---:|---:|
| Correct answers | 2 | 2 |
| Partly correct answers | 3 | 1 |
| Incorrect answers | 3 | 5 |
| Average latency (s) | 25.9 | 6.9 |
| Average tool calls | 3.6 | 2.6 |
| Average tokens | 15,273 | 12,654 |
| MaxTokensReachedException | 5 | 5 |

My prediction was partially confirmed. Disabling thinking
reduced the average response time by approximately 73%
and reduced token usage. However, the number of token
limit exceptions remained the same.

The quality of the answers decreased, and DaMi did not
use suggest_k in any of the exam questions.

Therefore, disabling thinking did not solve the original
problem. Although the agent became faster, it performed
worse overall.

Since only one exam was conducted for each configuration,
we cannot draw definitive conclusions about the cause
of the token limit exceptions.

We decided to keep thinking enabled for the following steps.

#### Evidence

- evidence/case4/exam-step2-nothink-20261229-135221.csv
- evidence/case4/exam-step2-nothink-20261229-135221.md
- evidence/case4/step2_nothink_answers.pdf
- evidence/case4/step2_nothink_grades.png

---

## Case 5: Step 3, recorder fix and mini harness

**Roles:** Pilot = Χριστίνα Τοκαμάνη· Scientist = Χριστίνα Τοκαμάνη

**Prediction (committed before the run):**
> Μετά τη διόρθωση του recorder, στην καρτέλα "Two instruments" του Streamlit οι στήλες "Run recorder" και "Strands" θα δείχνουν ίδιους αριθμούς tokens για κάθε run, και στα runs με πολλές κλήσεις του μοντέλου το άθροισμα θα είναι μεγαλύτερο από τα tokens της τελευταίας κλήσης. Για το mini harness περιμένουμε λιγότερα tokens ανά κλήση από τον DaMi (πολύ μικρότερο system prompt και μόνο 3 εργαλεία αντί για 11), αλλά πιο περιορισμένες δυνατότητες: δεν έχει όριο ιστορικού, hooks, plots ή καταγραφή runs.

**What we did:**

- Διαβάσαμε τον κώδικα των hooks (recorder, metrics, budget, guards) και του mini_loop.py.
- Στο recorder.py (συνάρτηση on_end) τα input_tokens και output_tokens αντικαθίσταντο σε κάθε κύκλο αντί να αθροίζονται (= αντί +=). Το επαληθεύσαμε σε παλιό run: στο run 20261220-173611-a988 οι τρεις κλήσεις είχαν 1954 + 2069 + 2539 = 6562 tokens in, ενώ το πεδίο input_tokens του recorder έγραφε 2539.
- Διορθώσαμε τις δύο γραμμές σε +=.
- Το exam.py παίρνει τα tokens από το accumulated_usage του Strands και όχι από το πεδίο του recorder, άρα τα tokens του exam δεν επηρεάστηκαν από το λάθος.
- Υλοποιήσαμε τα 3 TODO του mini_loop.py: αποθήκευση της απάντησης του μοντέλου στο ιστορικό, τερματισμός όταν δεν υπάρχουν tool calls, εκτέλεση των εργαλείων και επιστροφή των αποτελεσμάτων στο μοντέλο.
- Δοκιμάσαμε το mini harness και τον κανονικό DaMi με τις ερωτήσεις Q1 και Q2 του exam.
- Επαληθεύσαμε τη διόρθωση του recorder μέσω του JSONL αρχείου και της καρτέλας Two instruments.
- Δεν εγκαταστήσαμε Docker. Σύμφωνα με τις οδηγίες της εργασίας, παραλείψαμε τις πρακτικές δοκιμές με Grafana και Langfuse, αλλά μελετήσαμε τον αντίστοιχο κώδικα στα metrics.py και telemetry.py.

### Experiment 1: Recorder validation

Στο run 20261229-141101-1bb5 καταγράφηκαν δύο κλήσεις του μοντέλου:

| Metric | Call 1 | Call 2 | Total |
|---|---:|---:|---:|
| Input tokens | 2902 | 3372 | 6274 |
| Output tokens | 88 | 360 | 448 |
| Total tokens | 2990 | 3732 | 6722 |

Με τον προηγούμενο κώδικα θα καταγράφονταν μόνο 3732 tokens αντί για 6722, δηλαδή περίπου 44.5% λιγότερα.

Πραγματοποιήσαμε επίσης μια νέα εκτέλεση της Q1 στο Streamlit και συγκρίναμε τους δύο μηχανισμούς καταμέτρησης στην καρτέλα Two instruments.

| Metric | Run recorder | Strands |
|---|---:|---:|
| Model calls | 2 | 2 |
| Input tokens | 6274 | 6274 |
| Output tokens | 414 | 414 |
| Tool calls with an error | 0 | 0 |

Οι μετρήσεις συμφωνούν πλήρως στη συγκεκριμένη εκτέλεση.

### Experiment 2: Mini harness vs Strands

Χρησιμοποιήσαμε το ίδιο τοπικό μοντέλο qwen3.5:9b μέσω Ollama, με context length 4096.

#### Q1: Which tables do we have, and how many rows does each one have?

| Metric | Mini | Strands |
|---|---:|---:|
| Model calls | 3 | 2 |
| Tool calls | 6 | 1 |
| Input tokens | 1746 | 6274 |
| Output tokens | 213 | 448 |
| Total tokens | 1959 | 6722 |
| Correctness | Yes | Yes |
Ο Mini χρησιμοποίησε το list_tables και στη συνέχεια το count_rows για κάθε έναν από τους πέντε πίνακες. Ο Strands χρησιμοποίησε μόνο το list_tables, το οποίο επιστρέφει ήδη τον αριθμό γραμμών και πρόσθετες πληροφορίες.
Παρόλο που ο Mini έκανε περισσότερες κλήσεις εργαλείων, κατανάλωσε περίπου 70.9% λιγότερα tokens.

#### Q2: Segment our customers. How many segments are there, and what are they?

| Metric | Mini | Strands |
|---|---:|---:|
| Model calls | 3 | Not available |
| Tool calls | 2 | 3 |
| Input tokens | 1653 | Not available |
| Output tokens | 94 | Not available |
| Total tokens | 1747 | Not available |
| MaxTokensReachedException | No | Yes |
| Correctness | Partly | No |

Ο Mini χρησιμοποίησε το list_tables και το kmeans_sizes με n_clusters=5. Επέστρεψε τα μεγέθη των πέντε clusters, αλλά δεν αιτιολόγησε την επιλογή του k ούτε περιέγραψε τα χαρακτηριστικά των ομάδων.
Ο Strands χρησιμοποίησε τα get_workspace_paths, list_tables και describe_table, αλλά σταμάτησε με MaxTokensReachedException πριν πραγματοποιήσει clustering.

#### Limitations of the comparison

Οι δύο harnesses δεν έχουν ακριβώς τις ίδιες ρυθμίσεις:

- Mini: 3 εργαλεία, μικρό system prompt,
  thinking=False, temperature=0.2.
- Strands: 14 εργαλεία, μεγαλύτερο system prompt,
  thinking=True, temperature=0.7.
Επομένως, δεν μπορούμε να αποδώσουμε τη διαφορά στην κατανάλωση tokens αποκλειστικά στην υλοποίηση του harness. Επίσης, οι μεμονωμένες εκτελέσεις δεν αποδεικνύουν την ακριβή αιτία του MaxTokensReachedException.

**Evidence:**

- evidence/step3/20261220-173611-a988.jsonl
- evidence/case5/20261229-141101-1bb5.jsonl
- evidence/case5/mini_q1.png
- evidence/case5/strands_q1.png
- evidence/case5/mini_q2.png
- evidence/case5/strands_q2_error.png
- evidence/case5/recorder_validation.png

**Reflection questions:**

### Q1. What is the Grafana UI displaying?

Το Grafana παρουσιάζει αριθμητικές μετρήσεις που αποστέλλονται στη VictoriaMetrics μέσω του VictoriaMetricsHook. Από τον κώδικα του metrics.py είδαμε ότι καταγράφονται η διάρκεια των κλήσεων μοντέλου και εργαλείων, τα input/output tokens, ο αριθμός κλήσεων, η συνολική διάρκεια κάθε run, το context limit και οι λόγοι τερματισμού του μοντέλου.
Αυτές οι πληροφορίες βοηθούν στον εντοπισμό καθυστερήσεων, αυξημένης κατανάλωσης tokens και προβλημάτων απόδοσης. Δεν παρατηρήσαμε το πραγματικό dashboard λόγω απουσίας Docker.

### Q2. What is the Langfuse UI displaying?

Το Langfuse παρουσιάζει αναλυτικά traces των εκτελέσεων. Κάθε trace περιλαμβάνει spans για τις επιμέρους κλήσεις του μοντέλου και των εργαλείων.
Στο telemetry.py είδαμε ότι χρησιμοποιείται OpenTelemetry για την αποστολή των traces στο Langfuse. Η αναλυτική παρακολούθηση βοηθά να κατανοήσουμε την ακολουθία ενεργειών του agent, να εντοπίσουμε αποτυχημένες κλήσεις και να εξετάσουμε τις εισόδους και εξόδους του μοντέλου.

Δεν πραγματοποιήσαμε πραγματική παρατήρηση των traces.

### Q3. How many times is the system prompt included?

Το system prompt περιλαμβάνεται στο context κάθε κλήσης του LLM. Επομένως, εάν μία ερώτηση απαιτήσει τρεις κλήσεις του μοντέλου, το system prompt περιλαμβάνεται και στις τρεις.
Καθώς προστίθενται νέα μηνύματα και αποτελέσματα εργαλείων, αυξάνεται το μέγεθος του context, έως ότου εφαρμοστεί κάποιος περιορισμός ιστορικού ή context length.
Ο DaMi χρησιμοποιεί SlidingWindowConversationManager με window_size=8. Η εξήγησή μας βασίζεται στη μελέτη του κώδικα και όχι στην παρατήρηση πραγματικών Langfuse traces.

### Q4. How are hooks plugged into DaMi?

Τα hooks μπαίνουν στον agent στο src/dami/agent.py: η build_agent() φτιάχνει τη λίστα hooks = [recorder, VictoriaMetricsHook] και προσθέτει τα extra_hooks, και μετά περνά τη λίστα στο Agent(hooks=hooks).
Κάθε hook έχει μέθοδο register_hooks που δηλώνει σε ποια γεγονότα αντιδρά.
Για παράδειγμα, ο RunRecorder χρησιμοποιεί τα BeforeInvocationEvent, AfterToolCallEvent και AfterInvocationEvent.
Το ToolBudget θα το περνούσαμε στο extra_hooks ή θα το προσθέταμε στη λίστα hooks της build_agent().

### Q5. Why was the recorder computing fewer tokens?

Ο recorder κρατούσε μόνο τα tokens της τελευταίας κλήσης του μοντέλου, ενώ η VictoriaMetrics καταγράφει ένα δείγμα ανά κλήση.
Σε κάθε κλήση το μοντέλο ξαναπαίρνει το system prompt, τα schemas εργαλείων και το διαθέσιμο ιστορικό. Άρα το σύνολο των tokens μπορεί να είναι πολύ μεγαλύτερο από τα tokens της τελευταίας κλήσης.
Διορθώσαμε την αντικατάσταση των τιμών μετατρέποντας το = σε += και επαληθεύσαμε τη σωστή άθροιση με το JSONL αρχείο και την καρτέλα Two instruments.
Δεν πραγματοποιήθηκε ανεξάρτητη σύγκριση με Grafana και Langfuse.

### Q6. How does the mini harness compare against Strands?

Ο Mini υλοποιεί τον βασικό βρόχο ενός agent: καλεί το μοντέλο, εκτελεί τα εργαλεία, επιστρέφει τα αποτελέσματα και επαναλαμβάνει μέχρι να λάβει τελική απάντηση ή να φτάσει το όριο των 8 βημάτων.
Δεν διαθέτει διαχείριση ιστορικού αντίστοιχη με εκείνη του Strands, hooks, plots ή καταγραφή runs.
Ο Strands προσφέρει περισσότερες δυνατότητες και εργαλεία, διαχείριση ιστορικού, observability και μηχανισμούς επεκτασιμότητας.
Στην Q1 ο Mini ήταν σημαντικά οικονομικότερος σε tokens, παρόλο που χρειάστηκε περισσότερες κλήσεις εργαλείων. Στην Q2 ολοκλήρωσε την εκτέλεση, αλλά έδωσε ελλιπή απάντηση, ενώ ο Strands σταμάτησε λόγω token limit.
Καταλάβαμε ότι ένας πιο σύνθετος harness δεν εγγυάται πάντοτε καλύτερα αποτελέσματα, ιδιαίτερα όταν υπάρχουν περιορισμένοι υπολογιστικοί πόροι. Η επιλογή harness εξαρτάται από τις απαιτήσεις της εφαρμογής και τους διαθέσιμους πόρους.

**Prediction vs. result: what surprised us?**

> Η πρόβλεψη για τον recorder επιβεβαιώθηκε στις δοκιμές μας. Μετά τη διόρθωση, οι μετρήσεις συμφωνούν με τα αντίστοιχα αθροίσματα των επιμέρους κλήσεων και με τις μετρήσεις του Strands στο UI.
> Επιβεβαιώθηκε επίσης η πρόβλεψη για τη μικρότερη κατανάλωση tokens του Mini και τις περιορισμένες δυνατότητές του.
> Αυτό που μας εξέπληξε ήταν ότι ο Mini κατάφερε να εκτελέσει clustering στην Q2, ενώ ο πιο εξελιγμένος Strands δεν ολοκλήρωσε την ανάλυση λόγω MaxTokensReachedException.
> Ωστόσο, λόγω των διαφορετικών εργαλείων και ρυθμίσεων των δύο harnesses, δεν μπορούμε να αποδώσουμε τα αποτελέσματα αποκλειστικά στην αρχιτεκτονική τους.

**AI-assistant log:** one moment where our coding assistant was wrong, and how we found out.
> Ο βοηθός είχε υποθέσει ότι τα tokens του exam προέρχονται από το πεδίο του recorder που είχε το λάθος. Το διαψεύσαμε διαβάζοντας το exam.py, που χρησιμοποιεί το accumulated_usage του Strands.

### Experiment 3: Step 3 Exam

Επαναλάβαμε τις ίδιες 8 ερωτήσεις του exam, με το ίδιο
μοντέλο και τις ίδιες ρυθμίσεις όπως στο Step 2
(qwen3.5:9b, thinking=True, temperature=0.7, context=4096).

| Metric | Baseline | Step 2 | Step 3 |
|---|---:|---:|---:|
| Yes | 3 | 2 | 2 |
| Partly | 3 | 3 | 4 |
| No | 2 | 3 | 2 |
| Average latency (s) | 45.4 | 25.9 | 19.7 |
| Average tool calls | 4.9 | 3.6 | 3.6 |
| MaxTokensReachedException | 1 | 5 | 6 |

#### Step 3 grades

| Question | Grade |
|---|---|
| Q1 | Yes |
| Q2 | No |
| Q3 | Partly |
| Q4 | No |
| Q5 | Partly |
| Q6 | Partly |
| Q7 | Yes |
| Q8 | Partly |

#### Observations

- Η Q8 βελτιώθηκε από No σε Partly, καθώς δημιουργήθηκε
  διάγραμμα με 5 clusters, αλλά δεν υπολογίστηκε στην
  τελική απάντηση το ζητούμενο μέσο εισόδημα.
- Η μέση διάρκεια μειώθηκε από 25.9 σε 19.7 δευτερόλεπτα.
- Η μέση κατανάλωση tokens αυξήθηκε από 15273 σε 15917.
- Ο αριθμός των token limit exceptions αυξήθηκε από 5 σε 6.
- Ο αριθμός των σωστών απαντήσεων παρέμεινε σταθερός.
- Δεν μπορούμε να αποδώσουμε τις διαφορές στη διόρθωση
  του recorder, καθώς αυτή αφορά την καταγραφή των
  μετρήσεων και όχι τη συμπεριφορά του agent.
- Η μεταβλητότητα των απαντήσεων του μοντέλου μπορεί
  να εξηγεί μέρος των διαφορών.
- Το πρόβλημα του token limit παραμένει ανοιχτό.

#### Exam evidence

- evidence/case5/exam-step3-20261229-143058.csv
- evidence/case5/exam-step3-20261229-143058.md
- evidence/case5/step3_answers.pdf
- evidence/case5/step3_grades.png
