# Our DaMi case journal

Team: ΧΡΙΣΤΙΝΑ ΤΟΚΑΜΑΝΗ, ΠΑΡΑΣΚΕΥΗ ΠΟΛΥΖΟΥ

Rules: one section per case. Every claim points to evidence: a run id from `runs/`, an exam
summary file, a Grafana screenshot or a Langfuse trace. Write your prediction (and commit it)
BEFORE you run the experiment.

---

## Case 1: System prompt experiment (Haiku-only answers)

**Roles:** Pilot = _who types_ · Scientist = _who predicts and records_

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

**Roles:** Pilot = _who types_ · Scientist = _who predicts and records_

**Prediction (committed before the run):**
> Ο DaMi θα θυμάται το όνομα της ομάδας αν οι ενδιάμεσες ερωτήσεις είναι απλές, χωρίς εργαλεία. Αν οι ερωτήσεις χρησιμοποιούν εργαλεία, είναι πιο πιθανό να το ξεχάσει πιο γρήγορα, επειδή οι ερωτήσεις με εργαλεία καταλαμβάνουν περισσότερο χώρο στη μνήμη.

**What we did:**
- ...

**Evidence:** run ids `...`, screenshot `...`

**Reflection questions:** (answer the questions of this case from the README)
1. ...
2. ...

**Prediction vs. result: what surprised us?**
> ...

