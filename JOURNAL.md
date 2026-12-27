# Our DaMi case journal

Team: Paraskevi Polyzou, Christina Tokamani

Rules: one section per case. Every claim points to evidence: a run id from `runs/`, an exam
summary file, a Grafana screenshot or a Langfuse trace. Write your prediction (and commit it)
BEFORE you run the experiment.

---

## Case N: <title>

**Roles:** Pilot = _who types_ · Scientist = _who predicts and records_

**Prediction (committed before the run):**
> ...

**What we did:**
- ...

**Evidence:** run ids `...`, exam file `runs/exam-....csv`, screenshot `...`

**Reflection questions:** (answer the questions of this case from the README)
1. ...
2. ...

**Prediction vs. result: what surprised us?**
> ...

**AI-assistant log:** one moment where our coding assistant was wrong, and how we found out.
> ...




# Our DaMi case journal

Team: Paraskevi Polyzou, Christina Tokamani

Rules: one section per case. Every claim points to evidence: a run id from `runs/`, an exam
summary file, a Grafana screenshot or a Langfuse trace. Write your prediction (and commit it)
BEFORE you run the experiment.

---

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
> Υπέθεσε ότι ένα νέο module εργαλείων θα εμφανιστεί άμεσα με επανεκκίνηση/επανασύνδεση χωρίς έλεγχο της ρητής εγγραφής (`register`) και του import path του server — το διαπιστώσαμε όταν ο μετρητής παρέμεινε στα 11 tools.