"""
Traduzioni dell'interfaccia. La chiave è il testo italiano usato nel codice,
il valore è la traduzione inglese. Per aggiungere una frase nuova:
scrivila in italiano nel codice dentro _("..."), poi aggiungila qui sotto.
Se una traduzione manca, compare il testo italiano.
"""

LINGUE = ["it", "en"]

EN = {
    # --- accesso e account ---
    "Chi sei?": "Who are you?",
    "Lo chiediamo solo la prima volta: poi questo telefono si ricorda di te.":
        "We only ask the first time: after that this phone remembers you.",
    "Il tuo nome": "Your name",
    "— scegli —": "— choose —",
    "primo accesso": "first login",
    "Lascia vuoto se è il primo accesso": "Leave empty if this is your first login",
    "Entra": "Log in",
    "Non sei nell'elenco?": "Not on the list?",
    "Registrati": "Sign up",
    "Primo accesso": "First login",
    "Controlla nome e cognome e scegli un PIN di 4–8 cifre. Ti servirà solo se cambi telefono o esci.":
        "Check your first and last name and choose a 4–8 digit PIN. You will only need it if you change phone or log out.",
    "(facoltativa: serve per l'avviso del lunedì)": "(optional: used for the Monday reminder)",
    "Nuovo PIN": "New PIN",
    "Ripeti il PIN": "Repeat the PIN",
    "Attiva il mio account": "Activate my account",
    "Non sono {nome}": "I'm not {nome}",
    "Nuovo account": "New account",
    "Solo se il tuo nome non è già nell'elenco della pagina di accesso.":
        "Only if your name is not already on the list on the login page.",
    "PIN (4–8 cifre)": "PIN (4–8 digits)",
    "Crea account": "Create account",
    "Torna all'accesso": "Back to login",
    "Nome": "First name",
    "Cognome": "Last name",
    "Esci": "Log out",
    "Lingua": "Language",
    "Scegli il tuo nome dall'elenco.": "Choose your name from the list.",
    "Troppi tentativi sbagliati: riprova tra qualche minuto.": "Too many wrong attempts: try again in a few minutes.",
    "PIN sbagliato.": "Wrong PIN.",
    "Questo account è già stato attivato. Se non sei stato tu, avvisa l'amministratore.":
        "This account has already been activated. If it wasn't you, tell the administrator.",
    "Account attivato! Da ora questo telefono si ricorda di te.": "Account activated! From now on this phone remembers you.",
    "Benvenuto! Il tuo account è pronto.": "Welcome! Your account is ready.",
    "Sei uscito. Per rientrare scegli il tuo nome e inserisci il PIN.":
        "You are logged out. To log back in, choose your name and enter your PIN.",
    "Inserisci nome e cognome.": "Enter your first and last name.",
    "Il PIN deve avere da 4 a 8 cifre.": "The PIN must have 4 to 8 digits.",
    "I due PIN non coincidono.": "The two PINs don't match.",
    "Indirizzo email non valido (puoi anche lasciarlo vuoto).": "Invalid email address (you can also leave it empty).",
    "Esiste già una persona con questo nome: cercala nell'elenco della pagina di accesso.":
        "Someone with this name already exists: look for it in the list on the login page.",

    # --- pagina principale ---
    "Ciao {nome}": "Hi {nome}",
    "il tuo debito": "you owe",
    "il tuo credito": "your credit",
    "sei in pari": "you're even",
    "Conferma": "Confirm",
    "Scegli con il +": "Choose with +",
    "a tuo carico": "you pay",
    "conto comune": "shared account",
    "sul conto {conto}": "paid by {conto}",
    "Togli uno": "Remove one",
    "Aggiungi uno": "Add one",
    "Ultimo:": "Last:",
    "Annulla": "Undo",
    "Saldi di tutti": "Everyone's balances",
    "Pagamenti tra persone": "Payments between people",
    "Ho comprato per il gruppo": "I bought for the group",
    "I miei movimenti": "My transactions",
    "Profilo ed email": "Profile & email",
    "Amministrazione": "Administration",
    "Ultimi movimenti": "Latest transactions",
    "registrato da {nome}": "recorded by {nome}",
    "annullato": "cancelled",
    "Puoi segnare al massimo {n} pezzi per prodotto.": "You can log at most {n} items per product.",
    "Scegli almeno un prodotto con il +.": "Choose at least one product with +.",
    "{cosa} sul conto {conto}": "{cosa} paid by {conto}",
    "Segnato: {cosa}{extra}. Il tuo saldo: {saldo}": "Logged: {cosa}{extra}. Your balance: {saldo}",
    "Questo movimento non si può più annullare. Chiedi all'amministratore.":
        "This transaction can no longer be undone. Ask the administrator.",
    "Movimento annullato.": "Transaction cancelled.",
    "Ricorda di lasciare pulito dopo aver consumato il caffè!": "Remember to leave it clean after having your coffee!",

    # --- avviso del lunedì ---
    "Avviso del lunedì": "Monday reminder",
    "Avviso del lunedì · il tuo saldo è {saldo}": "Monday reminder · your balance is {saldo}",
    "SALDA IL DEBITO, COMPRA IL CREDITO DI UN ALTRO UTENTE O COMPRA UNO DEI BENI":
        "SETTLE YOUR DEBT, BUY ANOTHER USER'S CREDIT OR BUY ONE OF THE GOODS",
    "Salda il debito": "Settle your debt",
    "Compra uno dei beni": "Buy one of the goods",
    "In credito ora:": "In credit now:",
    "Ho capito, nascondi fino a lunedì prossimo": "Got it, hide until next Monday",

    # --- manutenzione ---
    "Manutenzione della macchinetta": "Coffee machine maintenance",
    "Manutenzione della macchinetta da fare": "Coffee machine maintenance due",
    "Quando un lavoro è da fare, gli amministratori lo vedono in cima alla pagina principale. Con «Fatta» il conteggio riparte da oggi.":
        "When a job is due, administrators see it at the top of the main page. Tapping “Done” restarts the count from today.",
    "Lavoro": "Job",
    "ogni": "every",
    "Giorni": "Days",
    "giorni": "days",
    "ogni {n} giorni": "every {n} days",
    "ultima volta {n} giorni fa": "last done {n} days ago",
    "Ultima volta": "Last done",
    "Disattivato": "Disabled",
    "Da fare: scaduto da {n} giorni": "Due: overdue by {n} days",
    "Prossima: tra {n} giorni": "Next: in {n} days",
    "ultima fatta da {nome}": "last done by {nome}",
    "Eliminare questo promemoria e il suo storico?": "Delete this reminder and its history?",
    "Elimina": "Delete",
    "Fatta": "Done",
    "Fatta oggi: {nome}": "Done today: {nome}",
    "Aggiungi un promemoria": "Add a reminder",
    "es. Cambio filtro acqua": "e.g. Change water filter",
    "Ultime manutenzioni fatte": "Latest maintenance done",
    "Segnata come fatta: {nome}. Il prossimo promemoria tra {giorni} giorni.":
        "Marked as done: {nome}. Next reminder in {giorni} days.",
    "Servono un nome e un numero di giorni tra 1 e 730.": "A name and a number of days between 1 and 730 are required.",
    "Promemoria aggiunto: {nome}, ogni {giorni} giorni.": "Reminder added: {nome}, every {giorni} days.",
    "Promemoria eliminato: {nome}.": "Reminder deleted: {nome}.",
    "Data non valida (non può essere nel futuro).": "Invalid date (it can't be in the future).",
    "Promemoria aggiornato: {nome}.": "Reminder updated: {nome}.",
    "Pulizia della macchinetta": "Machine cleaning",
    "Decalcificazione": "Descaling",

    # --- amministrazione ---
    "Ogni lunedì (dalle 8:00) chi ha il saldo negativo vede in app il messaggio «{testo}».":
        "Every Monday (from 8:00) anyone with a negative balance sees the message “{testo}” in the app.",
    "Lo riceve anche per email.": "They also receive it by email.",
    "In negativo adesso:": "Negative right now:",
    "{n} senza email: vedono solo l'avviso in app": "{n} without email: they only see the in-app reminder",
    "attiva": "on",
    "mittente": "sender",
    "non configurata": "not set up",
    "vedi la guida, passo «Email del lunedì»": "see the guide, step “Monday email”",
    "Ultimo invio:": "Last sent:",
    "{n} email inviate su {tot}": "{n} of {tot} emails sent",
    "Errori: {errori}": "Errors: {errori}",
    "Email di prova a me": "Test email to me",
    "Invia adesso a tutti": "Send to everyone now",
    "Prova a secco: chi la riceverebbe e con quale testo (non spedisce nulla)":
        "Dry run: who would get it and with what text (sends nothing)",
    "Prova dell'avviso del lunedì": "Monday reminder test",
    "Prova a secco: questa pagina mostra chi riceverebbe l'email se partisse adesso e con quale testo. Non viene spedito nulla e il prossimo invio del lunedì non cambia.":
        "Dry run: this page shows who would get the email if it went out now, and with what text. Nothing is sent and the next Monday send is not affected.",
    "la ricevono per email: {n}": "getting it by email: {n}",
    "Mittente:": "Sender:",
    "Manca la password (CAFFE_SMTP_PASSWORD): le email non partono.":
        "The password (CAFFE_SMTP_PASSWORD) is missing: emails won't go out.",
    "Destinatari": "Recipients",
    "Nessuno è in negativo: questa settimana non partirebbe nessuna email.":
        "Nobody is negative: no email would go out this week.",
    "riceve l'email": "gets the email",
    "senza email: vede solo l'avviso in app": "no email: only sees the in-app reminder",
    "ha tolto la spunta nel Profilo: vede solo l'avviso in app":
        "unticked it in the Profile: only sees the in-app reminder",
    "Vedi il testo": "Show the text",
    "Oggetto:": "Subject:",
    "Prodotti e prezzi": "Products and prices",
    "Un nuovo prezzo vale solo per gli acquisti da ora in poi. Si può scegliere se paga chi lo prende oppure un conto comune (es. l'acqua per la macchinetta la paga la Macchinetta del caffè).":
        "A new price only applies to purchases from now on. You can choose whether the person who takes it pays, or a shared account (e.g. machine water is paid by the Coffee machine account).",
    "Nome prodotto": "Product name",
    "Prezzo in euro": "Price in euro",
    "Chi paga": "Who pays",
    "Paga chi lo prende": "Paid by whoever takes it",
    "Paga il conto {conto}": "Paid by {conto}",
    "Attivo": "Active",
    "Attivo (visibile a tutti)": "Active (visible to everyone)",
    "Aggiungi un prodotto": "Add a product",
    "Aggiungi": "Add",
    "Salva": "Save",
    "Segna un acquisto per conto di qualcuno": "Log a purchase on someone's behalf",
    "Per chi non ha il telefono, o per caricare qualcosa direttamente su un conto comune.":
        "For people without a phone, or to charge something directly to a shared account.",
    "Persona": "Person",
    "— persona o conto —": "— person or account —",
    "Prodotto": "Product",
    "Quantità": "Quantity",
    "Segna": "Log",
    "Rettifica / versamento": "Adjustment / deposit",
    "Per correggere un errore o registrare soldi versati a te o nella cassa. Importo positivo = più credito, negativo = più debito.":
        "To fix a mistake or record money paid to you or into the cash box. Positive amount = more credit, negative = more debt.",
    "es. 10 oppure -2,40": "e.g. 10 or -2.40",
    "Importo (€)": "Amount (€)",
    "Motivo (obbligatorio)": "Reason (required)",
    "Registra": "Save",
    "Persone e conti": "People and accounts",
    "conto": "account",
    "mai entrato": "never logged in",
    "non attivo": "inactive",
    "Aggiungi persona o conto": "Add person or account",
    "Saldo iniziale (facoltativo, es. -3,50)": "Starting balance (optional, e.g. -3.50)",
    "Saldo iniziale": "Starting balance",
    "Conto comune senza accesso (es. Cassa)": "Shared account without login (e.g. Cash box)",
    "Saldo attuale:": "Current balance:",
    "Email (per l'avviso del lunedì)": "Email (for the Monday reminder)",
    "Amministratore": "Administrator",
    "Conto senza accesso (es. Cassa)": "Account without login (e.g. Cash box)",
    "Se ha dimenticato il PIN o ha cambiato telefono, azzeralo: al prossimo accesso ne sceglierà uno nuovo.":
        "If they forgot the PIN or changed phone, reset it: they'll choose a new one at the next login.",
    "Non ha ancora fatto il primo accesso.": "They haven't logged in yet.",
    "Azzera PIN": "Reset PIN",
    "Email non configurata: vedi la guida (CAFFE_SMTP_USER e CAFFE_SMTP_PASSWORD).":
        "Email not set up: see the guide (CAFFE_SMTP_USER and CAFFE_SMTP_PASSWORD).",
    "Aggiungi prima la tua email nel Profilo.": "Add your email in your Profile first.",
    "Email di prova inviata a {email}.": "Test email sent to {email}.",
    "Invio non riuscito: {errore}": "Sending failed: {errore}",
    "Email non configurata: vedi la guida.": "Email not set up: see the guide.",
    "Avvisi inviati: {n} su {tot}.": "Reminders sent: {n} of {tot}.",
    "Servono un nome e un prezzo valido.": "A name and a valid price are required.",
    "{nome} aggiornato. Il prezzo vale per gli acquisti da ora in poi.":
        "{nome} updated. The price applies to purchases from now on.",
    "Prodotto aggiunto: {nome}.": "Product added: {nome}.",
    "Il nome è obbligatorio.": "The name is required.",
    "Saldo iniziale non valido.": "Invalid starting balance.",
    "Aggiunto: {nome}.": "Added: {nome}.",
    "Non puoi togliere a te stesso i permessi di amministratore o disattivarti.":
        "You can't remove your own administrator rights or deactivate yourself.",
    "Dati aggiornati.": "Details updated.",
    "PIN di {nome} azzerato: al prossimo accesso ne sceglierà uno nuovo.":
        "{nome}'s PIN reset: they'll choose a new one at the next login.",
    "Per la rettifica servono persona, importo (anche negativo) e motivo.":
        "An adjustment needs a person, an amount (negative allowed) and a reason.",
    "Rettifica registrata per {nome}: {importo}.": "Adjustment saved for {nome}: {importo}.",
    "Scegli persona, prodotto e una quantità valida.": "Choose a person, a product and a valid quantity.",
    "Segnato {cosa} a {nome}.": "Logged {cosa} for {nome}.",

    # --- saldi, movimenti, pagamenti, spese ---
    "Saldi": "Balances",
    "Debiti totali": "Total debts",
    "Crediti totali": "Total credits",
    "Ordina per:": "Sort by:",
    "nome": "name",
    "saldo": "balance",
    "nessun acquisto": "no purchases",
    "Scarica Excel": "Download Excel",
    "Movimenti": "Transactions",
    "Tutti i movimenti": "All transactions",
    "Solo i miei": "Only mine",
    "Vedi quelli di tutti": "See everyone's",
    "ultimi 300": "last 300",
    "Ancora nessun movimento.": "No transactions yet.",
    "Pagamenti": "Payments",
    "Dopo l'operazione: tu {mio}, {nome} passa da {da} a {a}.":
        "After this: you {mio}, {nome} goes from {da} to {a}.",
    "Ho dato dei soldi a qualcuno": "I gave money to someone",
    "Es. hai dato 5 € in contanti a chi è in credito: il tuo saldo sale, il suo scende.":
        "E.g. you gave €5 in cash to someone in credit: your balance goes up, theirs goes down.",
    "Mi prendo il debito di qualcuno": "I take over someone's debt",
    "Es. ti accolli i 4,18 € di un collega: il suo saldo sale, il tuo scende.":
        "E.g. you take on a colleague's €4.18: their balance goes up, yours goes down.",
    "es. 5 oppure 2,50": "e.g. 5 or 2.50",
    "Nota (facoltativa)": "Note (optional)",
    "Registrato. Il tuo saldo ora è {mio}; quello di {nome} è {suo}.":
        "Saved. Your balance is now {mio}; {nome}'s is {suo}.",
    "Scegli che tipo di operazione vuoi fare.": "Choose which kind of operation you want.",
    "Scegli la persona.": "Choose the person.",
    "Importo non valido (es. 5 oppure 2,50).": "Invalid amount (e.g. 5 or 2.50).",
    "Spesa": "Purchase",
    "Hai comprato caffè, cialde, zucchero o bicchierini per tutti? Registra la spesa: l'importo ti viene accreditato. La spesa è visibile a tutti nei movimenti.":
        "Did you buy coffee, pods, sugar or cups for everyone? Record the purchase: the amount is credited to you. Everyone can see it in the transactions.",
    "Cosa hai comprato": "What you bought",
    "es. 2 kg di caffè": "e.g. 2 kg of coffee",
    "Quanto hai speso (€)": "How much you spent (€)",
    "es. 18,90": "e.g. 18.90",
    "Inserisci l'importo e cosa hai comprato.": "Enter the amount and what you bought.",
    "Profilo": "Profile",
    "Mandami per email l'avviso del lunedì quando il mio saldo è negativo":
        "Email me the Monday reminder when my balance is negative",
    "Per ora l'amministratore non ha ancora attivato le email: l'avviso lo vedi comunque qui nell'app.":
        "The administrator hasn't turned on emails yet: you'll still see the reminder here in the app.",
    "Indirizzo email non valido.": "Invalid email address.",
    "Profilo aggiornato.": "Profile updated.",
    # --- come essere pagati e scheda della persona ---
    "Come vuoi essere pagato": "How you want to be paid",
    "Facoltativo. Quello che scrivi qui compare nella tua scheda, che vede chi ha fatto l'accesso all'app quando deve darti dei soldi. Lascia vuoto per non mostrarlo.":
        "Optional. What you enter here appears on your card, which anyone logged in to the app sees when they need to give you money. Leave it empty to keep it hidden.",
    "nome di paypal.me oppure email": "paypal.me name or email",
    "PayPal non valido: scrivi il tuo nome di paypal.me (es. mariorossi) oppure l'email del conto PayPal.":
        "Invalid PayPal: enter your paypal.me name (e.g. mariorossi) or the email of your PayPal account.",
    "IBAN non valido: controlla che sia completo e senza errori di battitura.":
        "Invalid IBAN: check that it is complete and has no typos.",
    "Vedi la tua scheda": "See your card",
    "Modifica nel profilo": "Edit in your profile",
    "Saldo": "Balance",
    "in debito": "in debt",
    "in credito": "in credit",
    "in pari": "even",
    "Come pagare": "How to pay",
    "Conto comune: metti i soldi nella cassa.": "Shared account: put the money in the cash box.",
    "Non ha indicato come preferisce essere pagato: chiediglielo.":
        "No preferred payment method given: ask them.",
    "Ho dato dei soldi a {nome}": "I gave money to {nome}",
    "Apri la scheda": "Open the card",
    # --- statistiche ---
    "Statistiche": "Statistics",
    "Consumi di": "Consumption of",
    "Conti comuni": "Shared accounts",
    "Persone": "People",
    "Tutti": "Everyone",
    "tu": "you",
    "Mostra": "Show",
    "Vedi i miei consumi": "See my consumption",
    "Vedi i suoi consumi": "See their consumption",
    "Oggi": "Today",
    "Questa settimana": "This week",
    "Questo mese": "This month",
    "Quest'anno": "This year",
    "Media al giorno negli ultimi 30 giorni:": "Daily average over the last 30 days:",
    "Periodo": "Period",
    "Settimane": "Weeks",
    "Mesi": "Months",
    "Anni": "Years",
    "Ancora nessun consumo segnato nell'app.": "Nothing recorded in the app yet.",
    "Contano gli acquisti segnati nell'app, non quelli del foglio cartaceo. Come nel saldo, l'acqua per la macchinetta conta sulla Macchinetta del caffè, non su chi l'ha presa.":
        "Only purchases recorded in the app count, not those from the paper sheet. As in the balances, water for the machine counts for the Coffee machine account, not for whoever took it.",
    "oggi": "today",
    "ieri": "yesterday",
    "questa settimana": "this week",
    "dal {data}": "from {data}",
    "Torna indietro": "Back",
    # --- barra in basso e spiegazioni dei prodotti ---
    "Indietro": "Back",
    "Home": "Home",
    "Navigazione": "Navigation",
    "Spiegazione sotto il prodotto (facoltativa)": "Explanation under the product (optional)",
    "Solo quando metti una bottiglia nuova nel serbatoio della macchinetta.":
        "Only when you put a new bottle in the machine's water tank.",
    "Solo se prendi un bicchierino senza caffè: quello del caffè è già contato.":
        "Only if you take a cup without coffee: the coffee's cup is already counted.",
    "Il bicchierino del caffè è già contato: «Bicchierino vuoto» serve solo se prendi un bicchierino senza caffè.":
        "The coffee's cup is already counted: “Empty cup” is only for when you take a cup without coffee.",

    # --- descrizioni dei movimenti ---
    "oggi {ora}": "today {ora}",
    "presa da {nome}": "taken by {nome}",
    "Saldo iniziale ({origine})": "Starting balance ({origine})",
    "Soldi dati a {nome}": "Money given to {nome}",
    "{nome} si è preso il tuo debito": "{nome} took over your debt",
    "Mi sono preso il debito di {nome}": "I took over {nome}'s debt",
    "Soldi ricevuti da {nome}": "Money received from {nome}",
    "Spesa per il gruppo: {cosa}": "Bought for the group: {cosa}",
    "Rettifica: {motivo}": "Adjustment: {motivo}",
    "foglio caffè": "coffee sheet",
    "foglio acqua": "water sheet",
    "foglio cartaceo": "paper sheet",
    "Caffè": "Coffee",
    "Acqua": "Water",
    "Acqua macchinetta": "Machine water",
    "Bicchierino vuoto": "Empty cup",
    # --- magazzino ---
    "Cialde": "Coffee pods",
    "Bottiglie": "Bottles",
    "Bicchierini": "Cups",
    "Magazzino": "Stock",
    "Merce per il magazzino": "Supplies for the stock",
    "Per ogni cosa che hai comprato scrivi quanti pezzi e quanto li hai pagati in tutto: servono per sapere quanta merce c'è.":
        "For each item you bought, enter how many pieces and how much you paid in total: this keeps track of the stock.",
    "pezzi": "pieces",
    "Pezzi di {nome}": "Pieces of {nome}",
    "Costo di {nome} in euro": "Cost of {nome} in euros",
    "Altro": "Other",
    "Cos'altro hai comprato": "What else you bought",
    "Quanto hai speso per il resto (€)": "How much you spent on the rest (€)",
    "Totale: {totale}": "Total: {totale}",
    "Scrivi quanti pezzi di {nome} hai comprato.": "Enter how many pieces of {nome} you bought.",
    "Scrivi quanto hai speso per {nome} (es. 4,50).": "Enter how much you spent on {nome} (e.g. 4.50).",
    "Scrivi cos'altro hai comprato.": "Enter what else you bought.",
    "Scrivi quanto hai speso per il resto.": "Enter how much you spent on the rest.",
    "Sta finendo la merce": "Supplies are running low",
    "ne restano {n}": "{n} left",
    "Se la compri tu, registrala in «Ho comprato per il gruppo» con pezzi e costo: l'importo ti viene accreditato.":
        "If you buy it, record it in “I bought for the group” with pieces and cost: the amount is credited to you.",
    "La compro io": "I'll buy it",
    "La quantità scende da sola a ogni acquisto (secondo le ricette qui sotto) e sale quando approvi una spesa con la merce. Quando conti i pezzi veri, scrivili in «Pezzi contati»: la differenza resta nel registro.":
        "The quantity goes down by itself with every purchase (following the recipes below) and goes up when you approve a group purchase with supplies. When you count the real pieces, enter them in “Pieces counted”: the difference stays in the log.",
    "Quando un articolo arriva alla soglia, compare l'avviso di comprarlo agli amministratori e a chi è in debito.":
        "When an item reaches its threshold, administrators and people in debt see a reminder to buy it.",
    "Articoli": "Items",
    "da contare": "to count",
    "da comprare": "to buy",
    "{n} pezzi": "{n} pieces",
    "Nome articolo": "Item name",
    "Soglia": "Threshold",
    "Pezzi contati": "Pieces counted",
    "Aggiungi un articolo": "Add an item",
    "Cosa consuma ogni prodotto": "What each product uses",
    "Pezzi scalati dal magazzino per ogni prodotto preso. Vale per gli acquisti da ora in poi.":
        "Pieces taken from the stock for each product. Applies to purchases from now on.",
    "{articolo} per {prodotto}": "{articolo} per {prodotto}",
    "Salva le ricette": "Save recipes",
    "Registro del magazzino": "Stock log",
    "Ancora nessun movimento di magazzino.": "No stock movements yet.",
    "consumo": "used",
    "conta": "count",
    "acquisto annullato": "purchase undone",
    "Servono un nome e una soglia (numero di pezzi, anche 0).": "A name and a threshold (number of pieces, even 0) are required.",
    "Scrivi quanti pezzi hai contato (un numero intero, anche 0).": "Enter how many pieces you counted (a whole number, even 0).",
    "{nome}: ora ne risultano {n}.": "{nome}: now {n} in stock.",
    "{nome} aggiornato.": "{nome} updated.",
    "Articolo aggiunto: {nome}. Inserisci quanti pezzi ci sono.": "Item added: {nome}. Enter how many pieces there are.",
    "Nelle ricette scrivi un numero di pezzi da 0 a 20.": "In the recipes, enter a number of pieces from 0 to 20.",
    "Ricette salvate: valgono per gli acquisti da ora in poi.": "Recipes saved: they apply to purchases from now on.",
    # --- novità e comunicazioni ---
    "Novità dell'aggiornamento": "What's new in this update",
    "Ho letto": "I've read it",
    "Comunicazione": "Announcement",
    "Comunicazioni a tutti": "Announcements to everyone",
    "Compare in home a tutti come notifica, finché ognuno non spunta «Ho letto». Puoi ritirarla quando non serve più.":
        "It appears on everyone's home page as a notification until each person ticks “I've read it”. You can withdraw it when it's no longer needed.",
    "Testo": "Text",
    "es. Domani la macchinetta è in manutenzione: niente caffè fino alle 11.":
        "e.g. Tomorrow the machine is being serviced: no coffee until 11.",
    "Pubblica": "Publish",
    "letta da {n} su {tot}": "read by {n} of {tot}",
    "ritirata": "withdrawn",
    "Ritira": "Withdraw",
    "Ritirare questa comunicazione? Non comparirà più a nessuno.": "Withdraw this announcement? Nobody will see it any more.",
    "Scrivi il testo della comunicazione (al massimo {n} caratteri).": "Write the announcement text (at most {n} characters).",
    "Comunicazione pubblicata: la vedono tutti in home finché non spuntano «Ho letto».":
        "Announcement published: everyone sees it on the home page until they tick “I've read it”.",
    "Comunicazione ritirata: non compare più a nessuno.": "Announcement withdrawn: nobody sees it any more.",
    # --- messaggi personali ---
    "Comunicazioni e messaggi": "Announcements and messages",
    "Compare in home come notifica, finché ognuno non spunta «Ho letto». Puoi mandarla a tutti o solo ad alcune persone, e ritirarla quando non serve più.":
        "It appears on the home page as a notification until each person ticks “I've read it”. You can send it to everyone or only to some people, and withdraw it when it's no longer needed.",
    "A tutti": "To everyone",
    "Solo a persone scelte": "Only to selected people",
    "Cerca un nome…": "Search a name…",
    "Scelte: {n}": "Selected: {n}",
    "Scegli almeno una persona a cui mandare il messaggio.": "Choose at least one person to send the message to.",
    "Messaggio inviato a {nomi}: lo vedono solo loro, in home, finché non spuntano «Ho letto».":
        "Message sent to {nomi}: only they see it, on the home page, until they tick “I've read it”.",
    "Messaggio per te": "Message for you",
    "a tutti": "to everyone",
    "a {nomi}": "to {nomi}",
    "Scrivi un messaggio a {nome}": "Write a message to {nome}",
    # --- esito delle richieste (issue #1): messaggio a chi le ha fatte, nella sua lingua ---
    "✅ La tua spesa per il gruppo «{cosa}» ({importo}) è stata approvata da {nome}: l'importo ti è stato accreditato.":
        "✅ Your purchase for the group “{cosa}” ({importo}) was approved by {nome}: the amount has been credited to you.",
    "❌ La tua spesa per il gruppo «{cosa}» ({importo}) è stata rifiutata da {nome}: non ti è stato accreditato niente.":
        "❌ Your purchase for the group “{cosa}” ({importo}) was rejected by {nome}: nothing has been credited to you.",
    "✅ Il tuo pagamento di {importo} a {altro} è stato confermato da {nome}: il tuo saldo è salito.":
        "✅ Your payment of {importo} to {altro} was confirmed by {nome}: your balance went up.",
    "❌ Il tuo pagamento di {importo} a {altro} è stato rifiutato da {nome}: il saldo non è cambiato.":
        "❌ Your payment of {importo} to {altro} was rejected by {nome}: your balance did not change.",
    "Motivo: {motivo}": "Reason: {motivo}",
    # --- acqua della macchinetta divisa tra chi prende caffè (issue #10) ---
    "ripartizione": "machine water share",
    "Acqua della macchinetta": "Machine water",
    "Acqua della macchinetta divisa tra {n} persone": "Machine water split among {n} people",
    "Acqua della macchinetta: quota per {n} caffè": "Machine water: share for {n} coffees",
    "L'acqua per la macchinetta la paga il conto «{conto}». Quando il suo debito arriva alla soglia, dividilo tra le persone attive che hanno preso caffè, in proporzione a quanti ne hanno presi dall'ultima divisione. Ognuno riceve un messaggio con la sua quota.": "Machine water is paid by the “{conto}” account. When its debt reaches the threshold, split it among the active people who took coffee, in proportion to how many they took since the last split. Everyone gets a message with their share.",
    "Debito del conto adesso:": "Account debt now:",
    "caffè contati: {n}": "coffees counted: {n}",
    "dall'ultima divisione ({data})": "since the last split ({data})",
    "da quando c'è l'app": "since the app started",
    "Anteprima: chi paga quanto": "Preview: who pays how much",
    "{n} caffè": "{n} coffees",
    "Dividere {debito} tra {n} persone come nell'anteprima?": "Split {debito} among {n} people as in the preview?",
    "Dividi adesso": "Split now",
    "Per ora non c'è niente da dividere.": "Nothing to split for now.",
    "Soglia in euro": "Threshold in euros",
    "Salva la soglia": "Save threshold",
    "Alla soglia gli amministratori vedono un avviso in home. 0 = nessun avviso. Una divisione sbagliata si annulla tutta da «Tutti i movimenti».": "At the threshold administrators see a reminder on the home page. 0 = no reminder. A wrong split can be undone entirely from “All movements”.",
    "Il conto «{conto}» è a {saldo}: dividi il debito dell'acqua tra chi prende caffè": "The “{conto}” account is at {saldo}: split the water debt among coffee drinkers",
    "Quando il suo debito arriva a {soglia}, un amministratore lo divide tra chi ha preso caffè, in proporzione ai caffè presi: ognuno riceve un messaggio con la sua quota.": "When its debt reaches {soglia}, an administrator splits it among the people who took coffee, in proportion to the coffees taken: everyone gets a message with their share.",
    "Non c'è niente da dividere: il conto non ha debito o nessuno ha preso caffè.": "Nothing to split: the account has no debt or nobody took coffee.",
    "Nel frattempo i numeri sono cambiati: controlla di nuovo l'anteprima e conferma.": "The numbers changed in the meantime: check the preview again and confirm.",
    "Debito dell'acqua diviso: {debito} tra {n} persone. Ognuno ha ricevuto un messaggio con la sua quota.": "Water debt split: {debito} among {n} people. Everyone got a message with their share.",
    "Soglia non valida (es. 3 oppure 2,50; 0 = nessun avviso).": "Invalid threshold (e.g. 3 or 2.50; 0 = no reminder).",
    "Soglia aggiornata: {soglia}.": "Threshold updated: {soglia}.",
    "☕ Acqua della macchinetta: ti sono stati addebitati {quota} per i tuoi {n} caffè dal {data}. Il debito del conto «{conto}» ({debito}) è stato diviso tra chi prende caffè.": "☕ Machine water: you have been charged {quota} for your {n} coffees since {data}. The debt of the “{conto}” account ({debito}) was split among coffee drinkers.",
    "☕ Acqua della macchinetta: ti sono stati addebitati {quota} per i tuoi {n} caffè. Il debito del conto «{conto}» ({debito}) è stato diviso tra chi prende caffè.": "☕ Machine water: you have been charged {quota} for your {n} coffees. The debt of the “{conto}” account ({debito}) was split among coffee drinkers.",
    # --- eliminare un profilo (issue #8) ---
    "Elimina il profilo": "Delete the profile",
    "Per chi non fa più parte del gruppo. Sparisce subito da accesso, saldi, pagamenti e statistiche. Per 3 giorni puoi ripristinarlo; dopo, nome, email, PayPal, IBAN e PIN vengono cancellati. I movimenti restano, perché servono ai saldi degli altri.": "For people who are no longer part of the group. It disappears at once from login, balances, payments and statistics. For 3 days you can restore it; after that, name, email, PayPal, IBAN and PIN are deleted. The movements stay, because the others' balances need them.",
    "Prima porta il saldo a 0 (con un pagamento o una rettifica): ora è {saldo}.": "First bring the balance to 0 (with a payment or an adjustment): it is now {saldo}.",
    "Eliminare il profilo di {nome}? Per 3 giorni potrai ripristinarlo.": "Delete {nome}'s profile? You can restore it for 3 days.",
    "Profilo eliminato": "Profile deleted",
    "Eliminato definitivamente: i dati personali sono stati cancellati. I suoi movimenti restano, con il nome «Persona eliminata».": "Permanently deleted: the personal data has been erased. Their movements stay, under the name “Persona eliminata”.",
    "Eliminato: {data}. Si può ripristinare fino a: {scadenza}. Dopo, nome, email, PayPal, IBAN e PIN vengono cancellati.": "Deleted: {data}. It can be restored until: {scadenza}. After that, name, email, PayPal, IBAN and PIN are erased.",
    "Ripristina il profilo": "Restore the profile",
    "Ripristina": "Restore",
    "Profili eliminati": "Deleted profiles",
    "Si possono ripristinare per 3 giorni; dopo, i dati personali vengono cancellati.": "They can be restored for 3 days; after that, the personal data is erased.",
    "eliminato: {data}": "deleted: {data}",
    "ripristinabile fino a: {data}": "restorable until: {data}",
    "Questo profilo non si può eliminare.": "This profile can't be deleted.",
    "Non puoi eliminare il tuo profilo.": "You can't delete your own profile.",
    "Il saldo di {nome} è {saldo}: prima portalo a 0 (con un pagamento o una rettifica), poi elimina il profilo.": "{nome}'s balance is {saldo}: first bring it to 0 (with a payment or an adjustment), then delete the profile.",
    "Ci sono richieste in attesa che riguardano {nome}: decidile o annullale prima.": "There are pending requests involving {nome}: decide or cancel them first.",
    "Profilo di {nome} eliminato. Puoi ripristinarlo per 3 giorni da Amministrazione → Profili eliminati.": "{nome}'s profile deleted. You can restore it for 3 days from Administration → Deleted profiles.",
    "Questo profilo non si può più ripristinare.": "This profile can no longer be restored.",
    "Profilo di {nome} ripristinato.": "{nome}'s profile restored.",
    "Il profilo è eliminato: ripristinalo prima di modificarlo.": "The profile is deleted: restore it before editing it.",
    "Questa richiesta è già stata decisa.": "This request has already been decided.",
    "Rifiutare questa richiesta? Se vuoi scrivi il motivo (facoltativo): chi l'ha fatta lo vedrà nel messaggio.":
        "Reject this request? You can write the reason (optional): the person who made it will see it in the message.",
    # --- bilancio del magazzino ---
    "Bilancio": "Balance sheet",
    "Bilancio del magazzino": "Stock balance sheet",
    "Bilancio: merce comprata, consumata e mancante, in euro": "Balance sheet: supplies bought, used and missing, in euros",
    "Visibile solo agli amministratori.": "Visible to administrators only.",
    "Conta tutto dalla prima volta che ogni articolo è stato contato. Gli euro sono calcolati al costo medio di un pezzo, cioè quanto è costato in media nelle spese approvate.":
        "Everything counts from the first time each item was counted. Euros use the average cost of one piece, i.e. what it cost on average in the approved group purchases.",
    "Ancora niente da mostrare: conta la merce in «Magazzino» e registra le spese con pezzi e costo.":
        "Nothing to show yet: count the supplies in “Stock” and record group purchases with pieces and cost.",
    "Merce comprata": "Supplies bought",
    "Merce consumata": "Supplies used",
    "In magazzino": "In stock",
    "Differenze delle conte": "Count differences",
    "costo sconosciuto": "unknown cost",
    "Costo sconosciuto: nessuna spesa approvata con questo articolo": "Unknown cost: no approved group purchase with this item",
    "costo medio {costo} al pezzo": "average cost {costo} per piece",
    "Iniziale (prima conta)": "Starting (first count)",
    "Comprati": "Bought",
    "Consumati (segnati nell'app)": "Used (recorded in the app)",
    "Mancano {n} pezzi rispetto a quelli segnati: probabilmente consumi non registrati.":
        "{n} pieces are missing compared to what was recorded: probably unrecorded consumption.",
    "Prodotti: incassi e costi": "Products: income and costs",
    "Solo gli acquisti segnati da quando c'è il magazzino.": "Only purchases recorded since the stock was set up.",
    "Il costo di un pezzo viene dalla ricetta (es. caffè = cialda + bicchierino) al costo medio.":
        "The cost of one piece comes from the recipe (e.g. coffee = pod + cup) at average cost.",
    "prezzo {prezzo}": "price {prezzo}",
    "costo": "cost",
    "margine": "margin",
    "Pezzi presi": "Pieces taken",
    "Incassato": "Income",
    "Costo della merce": "Cost of supplies",
    "Margine": "Margin",
    "Il prezzo non copre il costo della merce: valuta di aumentarlo.": "The price doesn't cover the cost of the supplies: consider raising it.",

    # --- Excel ---
    "Saldo (€)": "Balance (€)",
    "{nome} (n°)": "{nome} (qty)",
    "Tipo": "Type",
    "Ultimo movimento": "Last transaction",
    "Conto comune": "Shared account",
    "Sì": "Yes",
    "No": "No",
    "TOTALE": "TOTAL",
    "Data e ora": "Date and time",
    "Descrizione": "Description",
    "Registrato da": "Recorded by",
    "Annullato": "Cancelled",
    "acquisto": "purchase",
    "trasferimento": "transfer",
    "spesa": "group purchase",
    "rettifica": "adjustment",
    "iniziale": "starting balance",

    # --- errori ---
    "Ops": "Oops",
    "Torna alla pagina principale": "Back to the main page",
    "Sessione scaduta: ricarica la pagina e riprova.": "Session expired: reload the page and try again.",
    "Richiesta non valida.": "Invalid request.",
    "Questa pagina è riservata agli amministratori.": "This page is for administrators only.",
    "Pagina non trovata.": "Page not found.",

    # --- email del lunedì ---
    "nessuno al momento": "nobody right now",
    "{app}: il tuo saldo è {saldo}": "{app}: your balance is {saldo}",
    "Ciao {nome},": "Hi {nome},",
    "il tuo saldo su {app} è {saldo}.": "your balance on {app} is {saldo}.",
    "- Salda il debito o compra il credito di un altro utente: dai i soldi a chi è in credito e registralo":
        "- Settle your debt or buy another user's credit: give the money to someone in credit and record it",
    "  in «Pagamenti tra persone». In credito ora: {elenco}.":
        "  in “Payments between people”. In credit now: {elenco}.",
    "  in «Pagamenti tra persone». Chi è in credito ora (dal link vedi come vuole essere pagato):":
        "  in “Payments between people”. In credit now (the link shows how they want to be paid):",
    "- Compra uno dei beni: compra caffè, acqua o altro per il gruppo e registralo":
        "- Buy one of the goods: buy coffee, water or anything else for the group and record it",
    "  in «Ho comprato per il gruppo».": "  in “I bought for the group”.",
    "Apri l'app: {url}": "Open the app: {url}",
    "Questo avviso arriva ogni lunedì finché il saldo è negativo.":
        "This reminder arrives every Monday as long as your balance is negative.",
    "Per non riceverlo più per email: nell'app vai su Profilo e togli la spunta.":
        "To stop receiving it by email: in the app go to Profile and untick the box.",

    # --- richieste, accessi, limite di debito, come funziona ---
    "in attesa di approvazione":
        "waiting for approval",
    "Come funziona":
        "How it works",
    "Richieste da approvare: {n}":
        "Requests to approve: {n}",
    "Limite di debito":
        "Debt limit",
    "Chi supera il limite vede un avviso fisso in cima alla pagina. Puoi scegliere se gli acquisti oltre il limite vengono bloccati o se basta una conferma. 0 = nessun limite.":
        "Anyone over the limit sees a permanent warning at the top of the page. You can choose whether purchases over the limit are blocked or just need a confirmation. 0 = no limit.",
    "Limite (€)":
        "Limit (€)",
    "Avvisa e chiedi conferma (consigliato: nessuno smette di segnare i caffè)":
        "Warn and ask for confirmation (recommended: nobody stops logging coffees)",
    "Blocca gli acquisti finché non salda":
        "Block purchases until they settle",
    "Oltre il limite adesso: {n}":
        "Over the limit right now: {n}",
    "Richiesta inviata":
        "Request sent",
    "Un amministratore deve approvare il tuo accesso. Appena lo fa, questa pagina ti porta dentro l'app: non serve rifare niente.":
        "An administrator has to approve your access. As soon as they do, this page takes you into the app: you don't need to do anything again.",
    "Account:":
        "Account:",
    "Controlla di nuovo":
        "Check again",
    "Intanto leggi come funziona":
        "Meanwhile, read how it works",
    "Non sono io / esci":
        "It's not me / log out",
    "In breve":
        "In short",
    "Inquadra il QR sulla macchinetta, oppure apri l'icona sulla schermata Home.":
        "Scan the QR code on the machine, or open the icon on your Home screen.",
    "Tocca + su quello che prendi e poi Conferma. Puoi segnare più cose insieme.":
        "Tap + on what you take, then Confirm. You can log several things at once.",
    "Il costo viene scalato dal tuo saldo. Se sbagli, puoi annullare entro 10 minuti.":
        "The cost is deducted from your balance. If you make a mistake, you can undo it within 10 minutes.",
    "Il tuo saldo":
        "Your balance",
    "Saldo positivo":
        "Positive balance",
    "credito: hai messo più soldi di quelli che hai consumato.":
        "credit: you have put in more money than you have used.",
    "Saldo negativo":
        "Negative balance",
    "debito: hai consumato più di quello che hai pagato.":
        "debt: you have used more than you have paid.",
    "Caffè e acqua hanno un saldo unico. L'acqua per la macchinetta la paga il conto comune «Macchinetta del caffè».":
        "Coffee and water share one balance. Water for the machine is paid by the shared “Coffee machine” account (Macchinetta del caffè).",
    "Saldi e movimenti sono visibili a tutti, come sul foglio appeso al muro.":
        "Balances and transactions are visible to everyone, just like on the sheet on the wall.",
    "Come rientrare dal debito":
        "How to get out of debt",
    "compra il credito di un altro": "buy someone else's credit",
    "in «Pagamenti tra persone» trovi chi è in credito, dal credito più alto: dai i soldi a una di queste persone (tocca il suo nome per vedere il suo PayPal o IBAN) e registralo con «Ho dato dei soldi a qualcuno». Conta quando lei conferma di averli ricevuti. La cassa non si usa per saldare.":
        "in “Payments between people” you find who is in credit, highest first: give the money to one of them (tap their name to see their PayPal or IBAN) and record it with “I gave money to someone”. It counts once they confirm they received it. The cash box is not used to settle debts.",
    "compra caffè, cialde, bottiglie, bicchierini o altro per il gruppo e registralo in «Ho comprato per il gruppo». Per cialde, bottiglie e bicchierini scrivi quanti pezzi e quanto li hai pagati. Il credito arriva quando un amministratore approva.":
        "buy coffee, pods, bottles, cups or anything else for the group and record it in “I bought for the group”. For pods, bottles and cups enter how many pieces and how much you paid. The credit arrives once an administrator approves.",
    # --- come funziona: il profilo ---
    "Imposta il tuo profilo (fallo subito)": "Set up your profile (do it now)",
    "Nella pagina principale tocca «👤 Profilo ed email».": "On the home page tap “👤 Profile and email”.",
    "Email": "Email",
    "scrivi il tuo indirizzo. Ogni lunedì, se il saldo è negativo, ti arriva l'avviso anche per email. Se non vuoi l'email togli la spunta: l'avviso lo vedi comunque nell'app.":
        "enter your address. Every Monday, if your balance is negative, you also get the reminder by email. If you don't want the email, untick the box: you still see the reminder in the app.",
    "serve a chi deve darti dei soldi. Puoi mettere uno o tutti e due:": "this is for whoever owes you money. You can add one or both:",
    "il tuo nome di paypal.me, cioè quello dopo «paypal.me/» (es. mariorossi). Va bene anche incollare il link intero o scrivere l'email del conto PayPal.":
        "your paypal.me name, i.e. what comes after “paypal.me/” (e.g. mariorossi). You can also paste the whole link or enter the email of your PayPal account.",
    "anche con spazi e minuscole. L'app controlla le cifre: se c'è un errore di battitura non lo salva e te lo dice.":
        "spaces and lowercase are fine. The app checks the digits: if there's a typo it won't save it and tells you.",
    "Tocca «Salva». Con «Vedi la tua scheda» controlli cosa vedono gli altri.": "Tap “Save”. With “See your card” you check what others see.",
    "PayPal e IBAN li vede solo chi ha fatto l'accesso all'app, nella tua scheda (toccando il tuo nome in «Saldi di tutti» o scegliendoti in «Pagamenti tra persone»). Non compaiono nella lista dei saldi né nell'Excel. Per toglierli svuota il campo e salva.":
        "PayPal and IBAN are only visible to people logged in to the app, on your card (by tapping your name in “Everyone's balances” or choosing you in “Payments between people”). They don't appear in the balance list or in the Excel file. To remove them, empty the field and save.",
    "Apri il tuo profilo": "Open your profile",
    "Come pago chi è in credito?": "How do I pay someone in credit?",
    "Tocca il suo nome in «Saldi di tutti»: nella scheda trovi il suo PayPal o IBAN. Dopo averlo pagato registralo in «Pagamenti tra persone».":
        "Tap their name in “Everyone's balances”: their card shows their PayPal or IBAN. After paying, record it in “Payments between people”.",
    "Tieni basso il debito":
        "Keep your debt low",
    "Caffè e acqua li ricompra chi anticipa i soldi: ogni euro di debito è un euro che un collega ha messo di tasca sua. Salda presto!":
        "Coffee and water are bought again by whoever fronts the money: every euro of debt is a euro a colleague paid out of their own pocket. Settle soon!",
    "Non aspettare l'avviso: salda appena arrivi a qualche euro di debito.":
        "Don't wait for the reminder: settle as soon as you owe a few euros.",
    "Ogni lunedì chi è in negativo riceve un avviso nell'app, e per email se l'ha inserita nel Profilo.":
        "Every Monday anyone with a negative balance gets a reminder in the app, and by email if they added it in their Profile.",
    "Il limite di debito è {limite}.":
        "The debt limit is {limite}.",
    "Oltre il limite l'app blocca gli acquisti finché non saldi.":
        "Over the limit the app blocks purchases until you settle.",
    "Oltre il limite compare un avviso fisso e ogni acquisto va confermato.":
        "Over the limit a permanent warning appears and every purchase must be confirmed.",
    "Per ora non c'è un limite di debito, ma un amministratore può impostarlo.":
        "There is no debt limit for now, but an administrator can set one.",
    "Chi è in credito può «vendere» il suo credito: è il modo più semplice per pareggiare i conti senza passare dalla cassa.":
        "People in credit can “sell” their credit: it's the easiest way to even things out without going through the cash box.",
    "Segna sempre tutto subito: un caffè non segnato lo paga qualcun altro.":
        "Always log everything right away: an unlogged coffee is paid for by someone else.",
    "Pulizia: lascia la postazione come vorresti trovarla":
        "Cleaning: leave the coffee corner the way you'd like to find it",
    "Butta la cialda o la capsula usata, il bicchierino e la paletta nei rifiuti giusti.":
        "Throw the used pod or capsule, the cup and the stirrer into the right bin.",
    "Asciuga gocce e schizzi sul piano e sotto l'erogatore.":
        "Wipe up drips and splashes on the counter and under the spout.",
    "Lava e rimetti a posto tazzine e cucchiaini che usi.":
        "Wash and put back the cups and spoons you use.",
    "Se la vaschetta delle capsule o quella di raccolta è piena, svuotala.":
        "If the capsule container or the drip tray is full, empty it.",
    "Se il serbatoio dell'acqua è quasi vuoto, riempilo con una bottiglia e segna «Acqua macchinetta».":
        "If the water tank is almost empty, refill it with a bottle and log “Machine water”.",
    "Se manca qualcosa (caffè, zucchero, bicchierini) o la macchinetta segnala un problema, avvisa un amministratore.":
        "If something is missing (coffee, sugar, cups) or the machine shows a problem, tell an administrator.",
    "Regole per essere corretti con tutti":
        "Rules to be fair to everyone",
    "Il primo accesso di ogni persona viene approvato da un amministratore.":
        "Everyone's first login is approved by an administrator.",
    "Spese e pagamenti tra persone contano solo dopo una conferma: nessuno può cambiare da solo il saldo di un altro.":
        "Group purchases and payments between people only count after a confirmation: nobody can change someone else's balance on their own.",
    "Ogni movimento resta registrato con data e autore. Gli errori si correggono chiedendo a un amministratore.":
        "Every transaction is recorded with date and author. Mistakes are fixed by asking an administrator.",
    "Domande frequenti":
        "Frequently asked questions",
    "Ho cambiato telefono o dimenticato il PIN.":
        "I changed phone or forgot my PIN.",
    "Chiedi a un amministratore di azzerare il PIN: al prossimo accesso ne sceglierai uno nuovo.":
        "Ask an administrator to reset your PIN: you'll choose a new one at your next login.",
    "Ho segnato qualcosa per sbaglio.":
        "I logged something by mistake.",
    "Tocca «Annulla» entro 10 minuti; dopo, chiedi a un amministratore.":
        "Tap “Undo” within 10 minutes; after that, ask an administrator.",
    "Posso usare l'app in inglese?":
        "Can I use the app in English?",
    "Sì: tocca IT / EN in alto a destra.":
        "Yes: tap IT / EN at the top right.",
    "come rientrare":
        "how to get even",
    "Hai {n} richieste da confermare":
        "You have {n} requests to confirm",
    "Hai 1 richiesta da confermare":
        "You have 1 request to confirm",
    "{n} tue richieste in attesa di conferma":
        "{n} of your requests are waiting for confirmation",
    "1 tua richiesta in attesa di conferma":
        "1 of your requests is waiting for confirmation",
    "Hai superato il limite di debito di {limite} · il tuo saldo è {saldo}":
        "You are over the debt limit of {limite} · your balance is {saldo}",
    "Questo avviso resta finché non torni sotto il limite.":
        "This warning stays until you're back under the limit.",
    "Oltre il limite di debito: salda prima di prendere altro":
        "Over the debt limit: settle before taking anything else",
    "So di essere oltre il limite di debito di {limite}: segna comunque e salderò presto":
        "I know I'm over the debt limit of {limite}: log it anyway, I'll settle soon",
    "Richieste":
        "Requests",
    "Conta quando l'altra persona conferma di aver ricevuto i soldi (per la Cassa conferma un amministratore).":
        "It counts once the other person confirms they received the money (for the Cash box an administrator confirms).",
    "Conta quando l'altra persona conferma di aver ricevuto i soldi. I versamenti ai conti comuni valgono subito.":
        "It counts once the other person confirms they received the money. Payments to shared accounts count right away.",
    "Per sicurezza un amministratore deve approvare il tuo primo accesso: dopo potrai usare l'app.":
        "For security, an administrator has to approve your first login: then you can use the app.",
    "Nuovi accessi da approvare":
        "New logins to approve",
    "Approva solo se sai chi è: chi viene approvato può segnare acquisti e pagamenti.":
        "Only approve if you know who it is: approved people can log purchases and payments.",
    "nuovo account":
        "new account",
    "per l'account «{nome}»":
        "for the account “{nome}”",
    "Approva":
        "Approve",
    "Rifiutare questa richiesta di accesso?":
        "Reject this login request?",
    "Rifiuta":
        "Reject",
    "Da confermare":
        "To confirm",
    "Niente da confermare.":
        "Nothing to confirm.",
    "in attesa di {nome}":
        "waiting for {nome}",
    "ferma da più di 3 giorni":
        "pending for more than 3 days",
    "Conferma solo se hai davvero ricevuto i soldi: il tuo saldo scenderà di {importo}.":
        "Only confirm if you really received the money: your balance will go down by {importo}.",
    "Rifiutare questa richiesta?":
        "Reject this request?",
    "Le mie richieste in attesa":
        "My pending requests",
    "Nessuna richiesta in attesa.":
        "No pending requests.",
    "aspetta l'ok di un amministratore":
        "waiting for an administrator's OK",
    "aspetta la conferma di {nome}":
        "waiting for {nome} to confirm",
    "Il credito arriva quando un amministratore approva la spesa. Le spese di un amministratore le approva un altro amministratore.":
        "The credit arrives once an administrator approves the purchase. An administrator's purchases are approved by another administrator.",
    "Spesa inviata. Sei l'unico amministratore: approvala tu in «Richieste».":
        "Purchase sent. You are the only administrator: approve it yourself in “Requests”.",
    "Spesa inviata: l'importo ti verrà accreditato quando un altro amministratore la approva.":
        "Purchase sent: the amount will be credited to you once another administrator approves it.",
    "è una tua spesa: puoi approvarla perché sei l'unico amministratore":
        "it's your own purchase: you can approve it because you are the only administrator",
    "da {nome}, l'admin che l'ha registrata": "by {nome}, the admin who recorded it",
    "Invia per approvazione":
        "Send for approval",
    "Il tuo accesso è stato approvato: benvenuto!":
        "Your access has been approved: welcome!",
    "Hai raggiunto il limite di debito di {limite}: salda il debito prima di prendere altro.":
        "You've reached the debt limit of {limite}: settle your debt before taking anything else.",
    "Sei oltre il limite di debito di {limite}: spunta la casella per confermare l'acquisto.":
        "You're over the debt limit of {limite}: tick the box to confirm the purchase.",
    "Pagamento inviato: conterà quando un amministratore confermerà di aver ricevuto i soldi.":
        "Payment sent: it will count once an administrator confirms they received the money.",
    "Pagamento inviato: conterà quando {nome} confermerà di aver ricevuto i soldi.":
        "Payment sent: it will count once {nome} confirms they received the money.",
    "Spesa inviata: l'importo ti verrà accreditato quando un amministratore la approva.":
        "Purchase sent: the amount will be credited to you once an administrator approves it.",
    "{nome} ha comprato per il gruppo: {cosa}":
        "{nome} bought for the group: {cosa}",
    "{nome} dice di aver dato dei soldi a {altro}":
        "{nome} says they gave money to {altro}",
    "Richiesta annullata.":
        "Request cancelled.",
    "Approvata: {cosa}":
        "Approved: {cosa}",
    "Rifiutata: {cosa}":
        "Rejected: {cosa}",
    "Accesso approvato: {nome}.":
        "Access approved: {nome}.",
    "Accesso rifiutato: {nome}.":
        "Access rejected: {nome}.",
    "Limite non valido (es. 10 oppure 7,50; 0 = nessun limite).":
        "Invalid limit (e.g. 10 or 7.50; 0 = no limit).",
    "Limite di debito tolto.":
        "Debt limit removed.",
    "Limite di debito: {limite} ({modo}).":
        "Debt limit: {limite} ({modo}).",
    "blocca gli acquisti":
        "blocks purchases",
    "avvisa e chiede conferma":
        "warns and asks for confirmation",

    # --- registro approvazioni ---
    "Registro approvazioni: chi ha approvato cosa":
        "Approvals log: who approved what",
    "Registro approvazioni":
        "Approvals log",
    "automatico":
        "automatic",
    "annullata dal richiedente":
        "cancelled by the requester",
    "Visibile solo agli amministratori: chi ha chiesto cosa, chi ha deciso e quando. Gli ultimi 300 per sezione; tutto lo storico è nel foglio «Approvazioni» dell'Excel.":
        "Visible to administrators only: who asked for what, who decided and when. The latest 300 per section; the full history is in the “Approvals” sheet of the Excel file.",
    "Tutto":
        "All",
    "Accessi":
        "Logins",
    "Spese":
        "Purchases",
    "Ancora nessuna decisione.":
        "No decisions yet.",
    "da {nome}":
        "by {nome}",
    "da console":
        "from the console",
    "Spese per il gruppo":
        "Group purchases",
    "registrata direttamente dall'admin {nome}":
        "recorded directly by admin {nome}",
    "da {nome}, che ha ricevuto i soldi":
        "by {nome}, who received the money",
    "richiesta del {data}":
        "requested {data}",
    "Approvazioni":
        "Approvals",
    "Richiesta da":
        "Requested by",
    "Esito":
        "Outcome",
    "Deciso da":
        "Decided by",
    "Data decisione":
        "Decision date",
    "approvata":
        "approved",
    "rifiutata":
        "rejected",
    "approvato":
        "approved",
    "rifiutato":
        "rejected",
    "Pagamento":
        "Payment",
    "Accesso":
        "Login",
    "console":
        "console",

    # --- QR ---
    "Attenzione: questo QR porta a {qr}, ma tu stai usando {attuale}. Controlla CAFFE_URL nel file WSGI su PythonAnywhere, poi premi Reload.":
        "Warning: this QR code points to {qr}, but you are using {attuale}. Check CAFFE_URL in the WSGI file on PythonAnywhere, then press Reload.",
    "Scarica l'immagine del QR":
        "Download the QR image",
    "Dall'icona sulla schermata Home l'iPhone non permette di stampare: tocca «Scarica l'immagine del QR» (poi Condividi → Stampa), oppure apri questa pagina in Safari.":
        "From the Home Screen icon the iPhone can't print: tap “Download the QR image” (then Share → Print), or open this page in Safari.",

    # --- backup settimanale ---
    "Backup settimanale":
        "Weekly backup",
    "Ogni lunedì (dalle 8:00) gli amministratori con l'email nel Profilo ricevono l'Excel e il database completo. Se l'account PythonAnywhere si perde, con il database si rimette tutto com'era.":
        "Every Monday (from 8:00) admins with an email in their Profile receive the Excel file and the full database. If the PythonAnywhere account is lost, the database puts everything back as it was.",
    "Lo ricevono:":
        "Sent to:",
    "nessuno":
        "nobody",
    "aggiungi la tua email nel Profilo":
        "add your email in your Profile",
    "Amministratori senza email (non lo ricevono): {nomi}":
        "Admins without an email (they don't get it): {nomi}",
    "Invia il backup adesso":
        "Send the backup now",
    "Puoi anche scaricarli quando vuoi con i pulsanti «Excel» e «Backup» in cima alla pagina.":
        "You can also download them anytime with the “Excel” and “Backup” buttons at the top of the page.",
    "Nessun amministratore ha l'email: aggiungi la tua nel Profilo.":
        "No admin has an email: add yours in your Profile.",
    "Backup inviato a: {nomi}":
        "Backup sent to: {nomi}",
    # email del backup
    "{app}: backup del {data}":
        "{app}: backup of {data}",
    "ecco il backup settimanale di {app}, con i dati aggiornati al {quando}.":
        "here is the weekly backup of {app}, with data up to {quando}.",
    "In allegato:":
        "Attached:",
    "- {file}: saldi, movimenti e approvazioni, da aprire con Excel;":
        "- {file}: balances, transactions and approvals, to open with Excel;",
    "- {file}: il database completo, serve per rimettere in piedi l'app.":
        "- {file}: the full database, used to bring the app back up.",
    "In negativo adesso: {n} persone, per un totale di {totale}.":
        "In debt right now: {n} people, {totale} in total.",
    "Conserva questa email: se l'account PythonAnywhere si perde, con il file .db si ripristina tutto (guida, «Ripristino da un backup»).":
        "Keep this email: if the PythonAnywhere account is lost, the .db file restores everything (guide, “Ripristino da un backup”).",
    "Contiene i dati del gruppo e i PIN cifrati: non inoltrarla.":
        "It contains the group's data and the encrypted PINs: don't forward it.",
    "Arriva ogni lunedì agli amministratori che hanno l'email nel Profilo.":
        "It arrives every Monday for admins who have an email in their Profile.",
    # --- issue #16: Amministrazione a tendine ---
    "Tocca una voce per aprirla.": "Tap a section to open it.",
    "Apri tutte": "Open all",
    "Chiudi tutte": "Close all",
    # --- issue #17: la Cassa non va in positivo ---
    "La Cassa non può andare in positivo: tiene i soldi veri, quindi il suo saldo resta a zero o sotto.":
        "The cash box cannot go positive: it holds the actual money, so its balance stays at zero or below.",
    "La Cassa tiene i soldi veri: il suo saldo resta a zero o sotto, quindi non accetta rettifiche che la porterebbero in positivo.":
        "The cash box holds the actual money: its balance stays at zero or below, so it does not accept adjustments that would make it positive.",
    "La Cassa è in positivo ({saldo}): non dovrebbe succedere. Controlla i suoi movimenti e riportala a zero con una rettifica negativa.":
        "The cash box is positive ({saldo}): this should not happen. Check its transactions and bring it back to zero with a negative adjustment.",
    # --- issue #18: saldare pagando chi è in credito ---
    "Salda il debito: paga chi è in credito": "Settle your debt: pay someone in credit",
    "Il tuo saldo è {saldo}. Dai i soldi a una di queste persone (dal credito più alto) e registralo qui sotto: conta quando lei conferma di averli ricevuti.":
        "Your balance is {saldo}. Give the money to one of these people (highest credit first) and record it below: it counts once they confirm they received it.",
    "Paga {importo} €": "Pay €{importo}",
    "Il tuo saldo è {saldo}, ma adesso nessuno è in credito.": "Your balance is {saldo}, but nobody is in credit right now.",
    "In credito (dal più alto)": "In credit (highest first)",
    "Altri": "Others",
    # --- issue #21: prezzo adattivo ---
    "Con il prezzo adattivo il prezzo è il costo della merce che il prodotto consuma (ricette in Magazzino), al costo medio della merce in magazzino, arrotondato per eccesso al centesimo. Si aggiorna da solo quando approvi una spesa con la merce.":
        "With adaptive pricing the price is the cost of the goods the product uses (recipes in Stock), at the average cost of the goods in stock, rounded up to the cent. It updates by itself when you approve a purchase with goods.",
    "Prezzo adattivo (segue il costo della merce)": "Adaptive price (follows the cost of the goods)",
    "Questo prodotto non consuma merce: il prezzo resta quello scritto.":
        "This product uses no goods: the price stays as written.",
    "Manca il costo di: {articoli}. Finché non c'è una spesa o un costo di riferimento in Magazzino, il prezzo resta quello scritto.":
        "Missing cost for: {articoli}. Until there is a purchase or a reference cost in Stock, the price stays as written.",
    "Ultimo cambio di prezzo: {data}, da {da} a {a} ({motivo}).": "Last price change: {data}, from {da} to {a} ({motivo}).",
    "Il costo medio di un pezzo è la media ponderata della merce in magazzino: ogni spesa approvata lo sposta in proporzione ai pezzi comprati. Da qui viene il prezzo adattivo dei prodotti. Il costo di riferimento serve per un articolo che non è mai stato comprato con una spesa, e per valutare la merce che c'era prima della prima spesa.":
        "The average cost of one piece is the weighted average of the goods in stock: each approved purchase moves it in proportion to the pieces bought. The adaptive price of the products comes from here. The reference cost is used for an item never bought with a purchase, and to value the goods that were there before the first purchase.",
    "Costo di riferimento (€ al pezzo)": "Reference cost (€ per piece)",
    "Costo medio di un pezzo adesso: {costo}": "Average cost of one piece now: {costo}",
    "Prezzi aggiornati dal costo della merce: {elenco}.": "Prices updated from the cost of the goods: {elenco}.",
    "{nome}: il prezzo adattivo partirà quando si conosce il costo di tutta la merce che consuma (una spesa approvata o un costo di riferimento in Magazzino).":
        "{nome}: the adaptive price will start once the cost of all the goods it uses is known (an approved purchase or a reference cost in Stock).",
    "Costo di riferimento non valido: il costo in euro di un pezzo, es. 0,02 (vuoto = nessuno).":
        "Invalid reference cost: the cost in euros of one piece, e.g. 0.02 (empty = none).",
    "spesa approvata": "approved purchase",
    "conta o costo in Magazzino": "count or cost in Stock",
    "ricette cambiate": "recipes changed",
    "prezzo adattivo attivato": "adaptive price turned on",
    "aggiornamento dell'app": "app update",
    "cambiato a mano": "changed by hand",
    # --- controllo dei conti ---
    "Controllo dei conti: è passato più di un mese dall'ultimo":
        'Accounts check: more than a month since the last one',
    'Controllo dei conti: non è ancora stato fatto':
        'Accounts check: not done yet',
    'Merce trovata alla prima conta':
        'Goods found at the first count',
    "cialde, bottiglie e bicchierini che c'erano già quando è partito il magazzino: nessuno li ha in credito nell'app":
        'pods, bottles and cups that were already there when stock tracking started: nobody has them as credit in the app',
    'Saldi iniziali dal foglio':
        'Starting balances from the paper sheet',
    'crediti e debiti di partenza: un credito iniziale è un debito del gruppo':
        'starting credits and debts: a starting credit is a debt of the group',
    'Margine sui prezzi':
        'Margin on prices',
    'quanto è stato incassato in più del costo della merce consumata; con il prezzo adattivo resta quasi fermo':
        'how much was collected above the cost of the goods used; with adaptive prices it barely moves',
    'Acquisti che non consumano merce':
        'Purchases that use no goods',
    'prodotti senza ricetta, e quelli segnati prima che ci fosse il magazzino':
        'products without a recipe, and those recorded before stock tracking existed',
    'Rettifiche':
        'Adjustments',
    'soldi accreditati (−) o addebitati (+) da un amministratore, conguagli compresi':
        'money credited (−) or charged (+) by an administrator, settlements included',
    'Spese «altro»':
        '“Other” purchases',
    'credito dato per cose che non entrano in magazzino (zucchero, decalcificante…)':
        "credit given for things that don't go into stock (sugar, descaler…)",
    'Pezzi spariti o trovati alle conte':
        'Pieces missing or found at counts',
    'di solito caffè non segnati: si vedono solo dopo una conta in Magazzino':
        'usually unrecorded coffees: they only show up after a count in Stock',
    'Controllo dei conti':
        'Accounts check',
    'Ogni saldo è un conto tra una persona e il gruppo: chi è in credito ha anticipato soldi e il gruppo glieli deve, chi è in debito li deve al gruppo. Il gruppo possiede la merce in magazzino. Quindi il patrimonio del gruppo è il valore della merce meno la somma di tutti i saldi.':
        "Each balance is an account between a person and the group: whoever is in credit advanced money and the group owes it to them, whoever is in debt owes it to the group. The group owns the goods in stock. So the group's net worth is the value of the goods minus the sum of all balances.",
    'Con il prezzo adattivo caffè e acqua costano quanto la merce, quindi il patrimonio dovrebbe restare fermo. Si muove solo per i motivi elencati qui sotto: ognuno ha una spiegazione.':
        'With adaptive prices coffee and water cost as much as the goods, so the net worth should stay still. It only moves for the reasons listed below: each one has an explanation.',
    'Adesso':
        'Now',
    'Merce in magazzino (al costo medio)':
        'Goods in stock (at average cost)',
    'Crediti delle persone (il gruppo li deve)':
        "People's credits (the group owes them)",
    'Debiti delle persone (li devono al gruppo)':
        "People's debts (they owe them to the group)",
    'Patrimonio del gruppo':
        "Group's net worth",
    'Senza costo, quindi non contati: {articoli}. Metti un costo di riferimento in Magazzino.':
        'No cost, so not counted: {articoli}. Set a reference cost in Stock.',
    'Da dove viene':
        'Where it comes from',
    'Patrimonio di partenza':
        'Starting net worth',
    'Variazione':
        'Change',
    'Patrimonio adesso':
        'Net worth now',
    "Restano {scarto} che queste voci non spiegano: succede con una giacenza negativa o una spesa annullata dopo l'approvazione. Conta i pezzi in Magazzino e ricontrolla.":
        "{scarto} remain that these items don't explain: it happens with negative stock or a purchase cancelled after approval. Count the pieces in Stock and check again.",
    'Le voci spiegano tutto il patrimonio, al centesimo.':
        'The items explain the whole net worth, to the cent.',
    'Controllo periodico':
        'Periodic check',
    'Conta i pezzi veri in Magazzino («Pezzi contati»): solo così si vedono i caffè non segnati.':
        'Count the real pieces in Stock (“Pieces counted”): only then do unrecorded coffees show up.',
    "Guarda qui sotto cos'è cambiato dall'ultimo controllo: ogni voce deve avere una spiegazione.":
        'Look below at what changed since the last check: every item must have an explanation.',
    'Se torna tutto, premi «Controllo fatto». Il prossimo controllo partirà da qui.':
        'If everything adds up, press “Check done”. The next check will start from here.',
    'Ultimo controllo: {data}.':
        'Last check: {data}.',
    'da allora':
        'since then',
    'Nessun cambiamento da spiegare.':
        'No changes to explain.',
    'Patrimonio':
        'Net worth',
    'Nessun controllo fatto finora.':
        'No check done so far.',
    "Rettifiche dall'ultimo controllo: {n}":
        'Adjustments since the last check: {n}',
    'Ultime rettifiche: {n}':
        'Latest adjustments: {n}',
    'Hai contato i pezzi in Magazzino e ogni voce ha una spiegazione?':
        'Did you count the pieces in Stock, and does every item have an explanation?',
    'Controllo fatto':
        'Check done',
    "Dopo {n} giorni dall'ultimo controllo gli amministratori vedono un promemoria in home.":
        '{n} days after the last check, administrators see a reminder on the home page.',
    "Controllo dei conti segnato come fatto: la prossima volta vedrai cos'è cambiato da oggi.":
        "Accounts check marked as done: next time you'll see what changed since today.",
}



def traduci(chiave, lingua, /, **valori):
    """Restituisce il testo nella lingua richiesta (l'italiano è la lingua di partenza)."""
    risultato = EN.get(chiave, chiave) if lingua == "en" else chiave
    return risultato.format(**valori) if valori else risultato
